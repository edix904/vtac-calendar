#!/usr/bin/env python3
"""Full-history store for Monash important dates.

Every feed in history/feeds.json is fetched daily. Events are upserted into
history/events_history.csv (one row per feed + event + instance) so nothing is ever lost when a
feed drops an item: a future event that vanishes is marked removed (removed_on), a past one simply
stops being updated. Field changes are appended to history/events_changes.csv.

    python history/important_dates_history.py fetch            # all feeds
    python history/important_dates_history.py fetch --feed vtac --ics saved.ics   # offline test
    python history/important_dates_history.py seed             # one-off seed from dashboard/snapshot
    python history/important_dates_history.py compare-au                           # AU page vs the official ICS
    python history/important_dates_history.py validate-own     # check dates/own_events.csv

Exit codes: 0 ok; 1 a feed or the page failed or looked broken (nothing written for it).
"""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
import os
import re
import sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CONFIG = os.path.join(HERE, "feeds.json")
HISTORY = os.path.join(HERE, "events_history.csv")
CHANGES = os.path.join(HERE, "events_changes.csv")
CHECKS = os.path.join(HERE, "source_checks.csv")
REVIEW = os.path.join(HERE, "review_items.csv")
DECISIONS = os.path.join(HERE, "decisions.csv")
CURRENT = os.path.join(HERE, "important_dates_current.csv")
OWN = os.path.join(ROOT, "dates", "own_events.csv")
MEL = ZoneInfo("Australia/Melbourne")
UA = "Mozilla/5.0 (compatible; vtac-calendar-history/1.0)"

HISTORY_COLS = ["key", "feed", "uid", "instance", "campus", "category", "start", "end_incl", "all_day",
                "title", "description", "status", "first_seen", "last_seen", "removed_on", "source"]
TRACKED = ["start", "end_incl", "title", "description", "status"]
CHANGE_COLS = ["seen_on", "key", "field", "old", "new"]
CHECK_COLS = ["checked_on", "kind", "date", "title", "detail"]
REVIEW_COLS = ["raised_on", "item_id", "kind", "feed", "key", "date", "old", "new", "days_ahead", "status", "detail"]
DECISION_COLS = ["decided_on", "item_id", "decision", "decided_by", "reason", "change_made"]
DECISIONS_DROP = {"drop"}
OWN_COLS = ["start", "end_incl", "title", "kind", "campus", "impact", "source", "added_by", "added_on", "status"]
OWN_KINDS = {"unplanned event", "monash connect event", "celebration", "outage", "campaign", "volume driver", "other"}
OWN_CAMPUSES = {"AUS", "MY", "ID", "ALL"}
OWN_STATUS = {"proposed", "approved", "rejected"}


# ----------------------------------------------------------------------------- csv helpers
def read_csv(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(path: str, cols: list[str], rows: list[dict]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


def load_config(path: str = CONFIG) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ----------------------------------------------------------------------------- parsing ICS
def _day(v) -> date:
    if isinstance(v, datetime):
        return (v.astimezone(MEL) if v.tzinfo else v).date()
    return v


def parse_ics(data: bytes | str, start: date, end: date) -> list[dict]:
    """Events of an ICS feed between start and end (recurrences expanded), one dict each."""
    import icalendar
    import recurring_ical_events
    cal = icalendar.Calendar.from_ical(data)
    out = []
    for ev in recurring_ical_events.of(cal).between(start, end + timedelta(days=1)):
        ds = ev.get("DTSTART")
        if ds is None:
            continue
        s = ds.dt
        all_day = not isinstance(s, datetime)
        e = ev.get("DTEND").dt if ev.get("DTEND") is not None else None
        s_day = _day(s)
        if e is None:
            e_incl = s_day
        elif all_day:
            e_incl = max(_day(e) - timedelta(days=1), s_day)
        else:
            e_day = _day(e)
            # a timed event ending exactly at midnight ends the day before
            e_incl = e_day - timedelta(days=1) if (isinstance(e, datetime) and e.astimezone(MEL).time() == datetime.min.time() and e_day > s_day) else e_day
        uid = str(ev.get("UID", ""))
        rid = ev.get("RECURRENCE-ID")
        recurring = ev.get("RRULE") is not None or rid is not None
        out.append({
            "uid": uid,
            "instance": s_day.isoformat() if recurring else "",
            "start": s_day.isoformat(), "end_incl": e_incl.isoformat(), "all_day": "1" if all_day else "0",
            "title": re.sub(r"\s+", " ", str(ev.get("SUMMARY", ""))).strip(),
            "description": re.sub(r"\s+", " ", str(ev.get("DESCRIPTION", ""))).strip()[:500],
            "status": str(ev.get("STATUS", "confirmed")).lower(),
        })
    return out


def _variants(url: str) -> list[str]:
    """Google redirects /ical/ID/ to /calendar/ical/ID/ with the @ unescaped, which can 404: try the escaped form too."""
    out = [url]
    m = re.match(r"https?://calendar\.google\.com/ical/([^/]+)/public/basic\.ics", url)
    if m:
        cid = m.group(1).replace("@", "%40")
        out.append(f"https://calendar.google.com/calendar/ical/{cid}/public/basic.ics")
    return out


def fetch_ics(url: str) -> bytes:
    tried = []
    for u in _variants(url):
        try:
            r = requests.get(u, headers={"User-Agent": UA}, timeout=60)
        except requests.RequestException as e:
            tried.append(f"{u}: {e}")
            continue
        if r.ok and b"BEGIN:VCALENDAR" in r.content[:2000]:
            print(f"  fetched {u} ({len(r.content)} bytes, {r.content.count(b'BEGIN:VEVENT')} VEVENT)", file=sys.stderr)
            return r.content
        tried.append(f"{u}: HTTP {r.status_code} (final {r.url})")
    raise RuntimeError("; ".join(tried))


# ----------------------------------------------------------------------------- upsert
def event_key(feed: str, ev: dict) -> str:
    return "|".join([feed, ev["uid"] or hashlib.md5((ev["title"] + ev["start"]).encode()).hexdigest()[:12], ev["instance"]])


def _canon(t: str) -> str:
    sys.path.insert(0, ROOT)
    import principal_dates as pdm
    global _RULES
    if "_RULES" not in globals():
        _RULES = pdm.load_rules()
    return _norm(pdm.normalise(t, _RULES).title or t)


def _similar(a: str, b: str) -> bool:
    if _canon(a) == _canon(b):
        return True
    wa, wb = set(_norm(a).split()), set(_norm(b).split())
    head = lambda t: _norm(t.split(":")[0])
    return (bool(wa and wb) and len(wa & wb) / min(len(wa), len(wb)) >= 0.6) or head(a) == head(b)


def _adopt_seed(mine: dict, seen: set, ev: dict, key: str, feed: dict) -> bool:
    """A live event that matches a seed row (same dates, similar title) takes over that row's history."""
    for r in mine.values():
        if r["first_seen"] == "seed" and r["key"] not in seen and r["start"] == ev["start"] and r["end_incl"] == ev["end_incl"] and _similar(r["title"], ev["title"]):
            del mine[r["key"]]
            r.update({"key": key, "uid": ev["uid"], "instance": ev["instance"], "source": "feed (seeded)",
                      **{c: ev.get(c, "") for c in ("all_day", "description", "status")}})
            r["title"] = ev["title"]
            mine[key] = r
            seen.add(key)
            return True
    return False


def _review(now: str, kind: str, feed: str, key: str, date_: str, old: str, new: str, detail: str = "") -> dict:
    iid = hashlib.md5(f"{kind}|{key}|{old}|{new}".encode()).hexdigest()[:12]
    ahead = (date.fromisoformat(date_) - date.fromisoformat(now)).days if date_ else ""
    return {"raised_on": now, "item_id": iid, "kind": kind, "feed": feed, "key": key, "date": date_, "old": old, "new": new,
            "days_ahead": ahead, "status": "open", "detail": detail}


def upsert(history: list[dict], feed: dict, events: list[dict], today: date, min_keep: float = 0.5):
    """Merge one feed's current events into the history. Returns (history, changes, stats, review_items).

    A moved date (same normalised title, different start) or a reworded title (same start) is one event that
    changed: the existing row is updated and the change logged, not a removal plus a new row. Dates that
    vanished or appeared are kept and listed as review items. Raises ValueError when the feed shrank
    suspiciously (fewer than min_keep of its known future events)."""
    fid, now = feed["id"], today.isoformat()
    mine = {r["key"]: r for r in history if r["feed"] == fid}
    had_live = any(r["first_seen"] != "seed" for r in mine.values())
    seen: set[str] = set()
    changes, review, new_rows = [], [], []
    in_feed = {event_key(fid, ev) for ev in events}
    for ev in events:
        k = event_key(fid, ev)
        if k in seen:      # duplicate UID+instance in one feed: keep the first
            continue
        seen.add(k)
        row = mine.get(k)
        if row is None:
            if _adopt_seed(mine, seen | in_feed, ev, k, feed):
                seen.add(k)
                mine[k]["last_seen"], mine[k]["removed_on"] = now, ""
                continue
            new_rows.append({"key": k, "feed": fid, "campus": feed["campus"], "category": feed["category"],
                             "first_seen": now, "last_seen": now, "removed_on": "", "source": "feed", **{c: ev.get(c, "") for c in ("uid", "instance", "start", "end_incl", "all_day", "title", "description", "status")}})
            continue
        for f in TRACKED:
            if row.get(f, "") != ev.get(f, ""):
                changes.append({"seen_on": now, "key": k, "field": f, "old": row.get(f, ""), "new": ev.get(f, "")})
                if f in ("start", "title") and row["start"] >= now:
                    review.append(_review(now, "moved" if f == "start" else "reworded", fid, k, ev["start"], row.get(f, ""), ev.get(f, ""), row["title"]))
                row[f] = ev.get(f, "")
        row["all_day"] = ev.get("all_day", row.get("all_day", ""))
        row["last_seen"], row["removed_on"] = now, ""
    # A Monash page moves on to the next year and drops the old one: those dates were not removed.
    page = feed.get("type") == "page" and events
    floor = max(now, min(e["start"] for e in events)[:4] + "-01-01") if page else now
    future_known = [r for r in mine.values() if r["start"] >= floor and not r["removed_on"] and r["first_seen"] != "seed"]
    gone = [r for r in future_known if r["key"] not in seen]
    n_known = len(future_known)
    # Pair what vanished with what appeared: one event that moved or was reworded, not two.
    for g in list(gone):
        match = next((n for n in new_rows if _canon(n["title"]) == _canon(g["title"]) and n["start"] != g["start"]
                      and (not page or n["start"][:4] == g["start"][:4])), None)
        kind = "moved"
        if match is None:
            same_day = [n for n in new_rows if n["start"] == g["start"]]
            gone_same_day = [x for x in gone if x["start"] == g["start"]]
            if len(same_day) == 1 and len(gone_same_day) == 1:
                match, kind = same_day[0], "reworded"
        if match is None:
            continue
        if all(g.get(f, "") == match.get(f, "") for f in ("start", "end_incl", "title")):
            # Same date and wording under a new ID (a feed re-keyed itself): follow the new key, nothing to review.
            g.update({"key": match["key"], "uid": match["uid"], "instance": match["instance"]})
            g["last_seen"], g["removed_on"] = now, ""
            seen.add(match["key"])
            new_rows.remove(match)
            gone.remove(g)
            continue
        for f in TRACKED:
            if g.get(f, "") != match.get(f, ""):
                changes.append({"seen_on": now, "key": g["key"], "field": f, "old": g.get(f, ""), "new": match.get(f, "")})
        review.append(_review(now, kind, fid, g["key"], match["start"], g["start"] if kind == "moved" else g["title"],
                              match["start"] if kind == "moved" else match["title"], g["title"]))
        g.update({c: match.get(c, "") for c in TRACKED + ["all_day"]})
        g["last_seen"], g["removed_on"] = now, ""
        mine[match["key"]] = g
        seen.add(match["key"])
        new_rows.remove(match)
        gone.remove(g)
    if n_known and n_known - len(gone) < min_keep * n_known:
        raise ValueError(f"{fid}: only {n_known - len(gone)} of {n_known} known future events are still in the feed")
    for r in gone:
        r["removed_on"] = now
        review.append(_review(now, "removed", fid, r["key"], r["start"], r["title"], "", "no longer in the feed"))
    if had_live:
        for r in [n for n in new_rows if n["start"] >= now]:
            review.append(_review(now, "added", fid, r["key"], r["start"], "", r["title"], "new in the feed"))
    elif feed.get("type") == "page" and events:
        lo, hi = min(e["start"] for e in events), max(e["start"] for e in events)
        for r in mine.values():
            if r["first_seen"] == "seed" and lo <= r["start"] <= hi and r["start"] >= now:
                review.append(_review(now, "seed_unmatched", fid, r["key"], r["start"], r["title"], "", "seeded from the sheet but not on the page"))
    history = history + new_rows
    stats = {"feed": fid, "seen": len(seen), "added": len(new_rows), "removed": len(gone), "changed": len(changes), "review": len(review)}
    return history, changes, stats, review


def fetch_page_events(feed: dict, html_path: str | None = None) -> list[dict]:
    """A Monash page as events: the Australian principal dates page (the official ICS only looks about two
    weeks ahead) or, with "parser": "holidays", the holidays and closedown page."""
    holidays = feed.get("parser") == "holidays"
    name = feed.get("id", "au-principal-dates") if holidays else "au-principal-dates"
    if html_path:
        html = open(html_path, encoding="utf-8").read()
    else:
        sys.path.insert(0, ROOT)
        from monash_fetch import fetch_html
        seen: list = []
        try:   # a stale archive copy would hide changes, so no Wayback
            html, _ = fetch_html(feed["url"], allow_wayback=False,
                                 expect="University holidays" if holidays else 'id="datesTable"', last_html=seen)
        except RuntimeError:
            os.makedirs(os.path.join(HERE, "debug"), exist_ok=True)   # uploaded by the workflow for diagnosis
            for i, (how, body) in enumerate(seen):
                with open(os.path.join(HERE, "debug", f"{name}-{i}-{how}.html"), "w", encoding="utf-8") as f:
                    f.write(body)
            raise
    rows = parse_holidays_page(html) if holidays else parse_au_page(html)
    minimum = 5 if holidays else 50
    if len(rows) < minimum:
        raise ValueError(f"{name} page parsed to only {len(rows)} rows; layout probably changed")
    os.makedirs(os.path.join(HERE, "pages"), exist_ok=True)
    with open(os.path.join(HERE, "pages", f"{name}.txt"), "w", encoding="utf-8") as f:
        f.write("".join(f"{r['date']}\t{r['title']}\n" for r in rows))
    out, seen = [], {}
    for r in rows:
        year = r["date"][:4]
        n = seen[r["title"], year] = seen.get((r["title"], year), 0) + 1
        # The same names recur every year and the page drops older years, so each year keeps its own rows.
        # Principal dates: only the year is in the ID, so a date moved within it updates the row.
        ident = f"{r['title']}|{r['date']}" if holidays else f"{r['title']}|{year}|{n}"
        h = hashlib.md5(ident.encode()).hexdigest()[:12]
        out.append({"uid": f"page-{h}", "instance": "", "start": r["date"], "end_incl": r["date"], "all_day": "1",
                    "title": r["title"], "description": "", "status": "confirmed"})
    return out


def add_review_items(items: list[dict]) -> None:
    """Append new review items; an item already listed (same id) is not repeated."""
    existing = read_csv(REVIEW)
    have = {r["item_id"] for r in existing}
    fresh = [i for i in items if i["item_id"] not in have]
    write_csv(REVIEW, REVIEW_COLS, existing + fresh)
    if not os.path.exists(DECISIONS):
        write_csv(DECISIONS, DECISION_COLS, [])


def write_current(history: list[dict]) -> int:
    """The table reports read: only live dates, one version of each. A review decision of drop removes a date."""
    drop_ids = {d["item_id"] for d in read_csv(DECISIONS) if d["decision"] in DECISIONS_DROP}
    drop_keys = {r["key"] for r in read_csv(REVIEW) if r["item_id"] in drop_ids}
    live = [r for r in history if not r["removed_on"] and r["key"] not in drop_keys]
    write_csv(CURRENT, [c for c in HISTORY_COLS if c not in ("removed_on",)], live)
    return len(live)


def cmd_fetch(a) -> int:
    cfg = load_config()
    today = date.fromisoformat(a.today) if a.today else datetime.now(MEL).date()
    start, end = date.fromisoformat(cfg["history_start"]), today + timedelta(days=cfg["days_forward"])
    history, bad = read_csv(HISTORY), 0
    all_changes = read_csv(CHANGES)
    reviews: list[dict] = []
    for feed in cfg["feeds"]:
        if a.feed and feed["id"] != a.feed:
            continue
        if feed.get("disabled"):
            print(f"WARNING {feed['id']} is disabled: {feed['disabled']}", file=sys.stderr)
            continue
        try:
            if feed.get("type") == "page":
                events, data = fetch_page_events(feed, a.html), b"page"
            else:
                data = open(a.ics, "rb").read() if a.ics else fetch_ics(feed["url"])
                events = parse_ics(data, start, end)
            if not events:
                if b"BEGIN:VEVENT" not in data:
                    raise ValueError("feed contains no events at all")
                print(f"WARNING {feed['id']}: feed has events but none between {start} and {end}; history unchanged", file=sys.stderr)
                continue
            history, ch, st, rv = upsert(copy.deepcopy(history), feed, events, today, min_keep=0.0 if a.allow_drop else 0.5)
        except Exception as e:  # noqa: BLE001 - one bad feed must not stop the others
            print(f"ERROR {feed['id']}: {e}", file=sys.stderr)
            bad += 1
            continue
        all_changes += ch
        reviews += rv
        print(f"{st['feed']}: {st['seen']} events, {st['added']} new, {st['removed']} removed, {st['changed']} field changes, {st['review']} for review")
    history.sort(key=lambda r: (r["start"], r["feed"], r["key"]))
    write_csv(HISTORY, HISTORY_COLS, history)
    write_csv(CHANGES, CHANGE_COLS, all_changes)
    add_review_items(reviews)
    write_current(history)
    return 1 if bad else 0


# ----------------------------------------------------------------------------- seed
SEED_FEED = {"Monash principal dates": "au-principal-dates", "Semester summary view": "semester-summary",
             "Monash holidays": "university-holidays", "NON University holidays": "non-university-holidays",
             "VTAC key dates": "vtac", "Monash Malaysia principal dates": "my-principal-dates",
             "Monash Indonesia principal dates": "id-principal-dates"}


def cmd_seed(a) -> int:
    """One-off: load the dashboard's listings (every date the sheet knew since 2023) as the starting history."""
    cfg = {f["id"]: f for f in load_config()["feeds"]}
    snap = json.load(open(os.path.join(ROOT, "dashboard", "snapshot", "listings.json"), encoding="utf-8"))["records"]
    today = a.today or datetime.now(MEL).date().isoformat()
    history = read_csv(HISTORY)
    have = {r["key"] for r in history}
    n = 0
    for rec in snap:
        for cal in rec["calendars"]:
            fid = SEED_FEED.get(cal)
            if not fid:
                continue
            h = hashlib.md5(f"{rec['title']}|{rec['start']}|{rec['end']}".encode()).hexdigest()[:12]
            key = f"{fid}|seed-{h}|"
            if key in have:
                continue
            have.add(key)
            history.append({"key": key, "feed": fid, "uid": f"seed-{h}", "instance": "", "campus": cfg[fid]["campus"],
                            "category": cfg[fid]["category"], "start": rec["start"], "end_incl": rec["end"], "all_day": "1",
                            "title": rec["title"], "description": "", "status": "confirmed", "first_seen": "seed",
                            "last_seen": "seed", "removed_on": "", "source": "seed from dashboard snapshot " + today})
            n += 1
    history.sort(key=lambda r: (r["start"], r["feed"], r["key"]))
    write_csv(HISTORY, HISTORY_COLS, history)
    print(f"seeded {n} rows ({len(history)} total)")
    return 0


# ----------------------------------------------------------------------------- AU page vs ICS
def _norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def parse_au_page(html: str) -> list[dict]:
    """Rows of the Australian principal dates table (#datesTable): month header rows carry the year and month."""
    from bs4 import BeautifulSoup
    table = BeautifulSoup(html, "html.parser").find(id="datesTable")
    if table is None:
        raise ValueError("principal dates table (#datesTable) not found; the page layout changed")
    out, year, month = [], None, None
    for tr in table.find_all("tr"):
        if tr.find("th"):
            year, month = int(tr.get("data-date-year")), int(tr.get("data-date-month"))
            continue
        tds = tr.find_all("td")
        m = re.search(r"(\d{1,2})\s*$", tds[0].get_text(" ", strip=True)) if len(tds) >= 2 else None
        if not m or year is None:
            continue
        out.append({"date": date(year, month, int(m.group(1))).isoformat(),
                    "title": re.sub(r"\s+", " ", tds[1].get_text(" ", strip=True))})
    return out


MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september",
          "october", "november", "december"]
HOLIDAY_HEADING = re.compile(r"University\s+(?:holidays|closedown)\s+(\d{4})(?:\s*[\u2013\u2014-]\s*(\d{4}))?", re.I)
DAY_MONTH = re.compile(r"(\d{1,2})\s+(" + "|".join(MONTHS) + r")(?:\s+(\d{4}))?", re.I)


def parse_holidays_page(html: str) -> list[dict]:
    """Days in the tables of the Monash holidays and closedown page (monash.edu/students/admin/dates/holidays).
    Each table follows a heading 'University holidays 2027' or 'University closedown 2026-2027' and has a
    holiday name and one or more dates per row ('Monday 28 December<br>Tuesday 29 December'). A date
    without a year takes the heading's year; in a two-year closedown, January is the second year, and in a
    one-year table a January after December is the next year. 'TBC' rows are skipped. Every row is a
    university closure ('University closed: Christmas Day'), except 'University reopens'."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html, "html.parser")
    out, seen = [], set()
    for table in soup.find_all("table"):
        head = table.find_previous(["h1", "h2", "h3", "h4", "h5"])   # the table's own heading, not an earlier one
        m = HOLIDAY_HEADING.search(head.get_text(" ", strip=True)) if head else None
        if m is None:
            continue
        first, second = int(m.group(1)), int(m.group(2) or m.group(1))
        had_december = False
        for tr in table.find_all("tr"):
            cells = tr.find_all(["td", "th"])
            if len(cells) < 2 or cells[0].name == "th" and not tr.find("td"):
                continue
            label = re.sub(r"\s+", " ", cells[0].get_text(" ", strip=True))
            label = re.sub(r"^20\d\d\s+", "", label)            # '2027 New Year's Day'
            for dm in DAY_MONTH.finditer(cells[1].get_text(" ", strip=True)):
                month = MONTHS.index(dm.group(2).lower()) + 1
                if dm.group(3):
                    year = int(dm.group(3))
                elif second != first:
                    year = second if month < 7 else first
                else:
                    year = first + 1 if month == 1 and had_december else first
                had_december = had_december or month == 12
                d = date(year, month, int(dm.group(1))).isoformat()
                if re.match(r"university reopens", label, re.I):
                    title = "University reopens"
                elif re.match(r"university closed", label, re.I):
                    title = "University closed"
                else:
                    title = f"University closed: {label}"
                if (d, title) not in seen:
                    seen.add((d, title))
                    out.append({"date": d, "title": title})
    return sorted(out, key=lambda r: (r["date"], r["title"]))


def compare_au(page_rows: list[dict], history: list[dict], today: date) -> list[dict]:
    """Page rows with no matching ICS event (same date, similar title) and the reverse, for the page's own date range."""
    if len(page_rows) < 50:
        raise ValueError(f"AU page parsed to only {len(page_rows)} rows; refusing to compare")
    total_page_rows = len(page_rows)
    live = [r for r in history if r["feed"] == "au-principal-dates-ics" and not r["removed_on"] and r["last_seen"] == today.isoformat()]
    if not live:
        raise ValueError("no Australian ICS events were fetched today; nothing to compare the page with")
    # Only the stretch of time the ICS itself covers: it is a rolling window, so earlier dates are not a gap.
    lo, hi = min(r["start"] for r in live), max(r["end_incl"] for r in live)
    ics = [r for r in live if lo <= r["start"] <= hi]
    page_rows = [p for p in page_rows if lo <= p["date"] <= hi]

    def covers(r, day):
        return r["start"] <= day <= r["end_incl"]

    def similar(a, b):
        wa, wb = set(_norm(a).split()), set(_norm(b).split())
        return bool(wa and wb) and len(wa & wb) / min(len(wa), len(wb)) >= 0.6

    sys.path.insert(0, ROOT)
    import principal_dates as pdm
    rules = pdm.load_rules()
    canon = lambda t: _norm(pdm.normalise(t, rules).title or t)
    now, out = today.isoformat(), []
    out.append({"checked_on": now, "kind": "coverage", "date": lo, "title": f"ICS covers {lo} to {hi}: {len(ics)} events",
                "detail": f"page has {total_page_rows} rows in total, {len(page_rows)} in that range"})
    for p in page_rows:
        p["canon"] = canon(p["title"])
    for r in ics:
        r["canon"] = canon(r["title"])
    for p in page_rows:
        if not any(covers(r, p["date"]) and (r["canon"] == p["canon"] or similar(r["canon"], p["canon"])) for r in ics):
            out.append({"checked_on": now, "kind": "on page, missing from ICS", "date": p["date"], "title": p["title"], "detail": ""})
    for r in ics:
        if not any(r["canon"] == p["canon"] or similar(r["canon"], p["canon"]) for p in page_rows if r["start"] <= p["date"] <= r["end_incl"]):
            out.append({"checked_on": now, "kind": "in ICS, missing from page", "date": r["start"], "title": r["title"], "detail": r["key"]})
    return out


def cmd_compare_au(a) -> int:
    """Sanity check: the official ICS against the page rows fetch saved (history/pages/au-principal-dates.txt)."""
    ics_feed = next((f for f in load_config()["feeds"] if f["id"] == "au-principal-dates-ics"), None)
    if ics_feed and ics_feed.get("disabled"):
        print(f"WARNING au-principal-dates-ics is disabled, skipping AU page vs ICS check: {ics_feed['disabled']}", file=sys.stderr)
        return 0
    today = datetime.now(MEL).date()
    path = os.path.join(HERE, "pages", "au-principal-dates.txt")
    try:
        rows = [dict(zip(("date", "title"), line.rstrip("\n").split("\t", 1))) for line in open(path, encoding="utf-8")]
        checks = compare_au(rows, read_csv(HISTORY), today)
    except (ValueError, OSError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 1
    write_csv(CHECKS, CHECK_COLS, checks)
    add_review_items([_review(today.isoformat(), "ics_mismatch", "au-principal-dates", c["kind"] + "|" + c["title"], c["date"], c["kind"], c["title"], c["detail"])
                      for c in checks if c["kind"] != "coverage"])
    print(f"AU page: {len(rows)} rows; {len(checks) - 1} difference(s) vs the ICS")
    for c in checks[:40]:
        print(f"  {c['kind']}: {c['date']} {c['title']}")
    return 0


# ----------------------------------------------------------------------------- own events
def validate_own(rows: list[dict]) -> list[str]:
    errs = []
    for i, r in enumerate(rows, start=2):
        try:
            s = date.fromisoformat(r["start"])
            e = date.fromisoformat(r["end_incl"] or r["start"])
            if e < s:
                errs.append(f"row {i}: end before start")
        except ValueError:
            errs.append(f"row {i}: start/end_incl must be YYYY-MM-DD")
        if not r["title"].strip():
            errs.append(f"row {i}: title is empty")
        if r["kind"].strip().lower() not in OWN_KINDS:
            errs.append(f"row {i}: kind must be one of {sorted(OWN_KINDS)}")
        if r["campus"].strip().upper() not in OWN_CAMPUSES:
            errs.append(f"row {i}: campus must be one of {sorted(OWN_CAMPUSES)}")
        if r["status"].strip().lower() not in OWN_STATUS:
            errs.append(f"row {i}: status must be one of {sorted(OWN_STATUS)}")
    return errs


def cmd_validate_own(a) -> int:
    rows = read_csv(OWN)
    errs = validate_own(rows)
    for e in errs:
        print("ERROR", e, file=sys.stderr)
    print(f"{len(rows)} own event row(s), {len(errs)} problem(s)")
    return 1 if errs else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch"); f.add_argument("--feed"); f.add_argument("--ics"); f.add_argument("--html"); f.add_argument("--allow-drop", action="store_true"); f.add_argument("--today"); f.set_defaults(fn=cmd_fetch)
    s = sub.add_parser("seed"); s.add_argument("--today"); s.set_defaults(fn=cmd_seed)
    c = sub.add_parser("compare-au"); c.set_defaults(fn=cmd_compare_au)
    v = sub.add_parser("validate-own"); v.set_defaults(fn=cmd_validate_own)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
