#!/usr/bin/env python3
"""Academic calendar attributes per day, for the shared date table (Gold.dimdate) in the lakehouse.

Reads history/important_dates_current.csv and writes history/date_attributes.csv: one row per date
from history_start (feeds.json) to the last principal date known, with columns per campus (AU, MY):

    AcademicPeriod<c>     main teaching period of the day (Semester 1, Summer A, ...), blank outside one
    AcademicPhase<c>      Orientation, Teaching, Mid-semester break, Swot vac, Exams, Non-teaching
    AcademicWeek<c>       teaching week 1..n, blank in other phases
    AcademicWeekIndex<c>  weeks since the period's first week (orientation week when listed), continuous
    AcademicWeekLabel<c>  e.g. "S1 Wk 3", "S1 Orientation", "S2 Exams"
    AcademicYear<c>       year the period's teaching starts in
    IsUniversityClosed<c> university closed (principal dates, Monash holidays, shutdowns to their reopening)
    IsBusinessDay<c>      Monday to Friday and not closed
    IsCensusDate<c>       census date of Semester 1 or 2 (MY also October intake)
    IsResultsReleaseDate<c>  results released for Semester 1 or 2 (MY also October intake)
    IsReEnrolmentOpenDate<c>       timely re-enrolment opens
    IsAllocatePreferenceOpenDate<c>  Allocate+ preference entry opens for Semester 1 or 2
    IsKeyDate<c>          any high-volume key date (the flags above, Semester 1/2 teaching start and end,
                          the university reopening); see KEY_MILESTONES
    KeyDateLabel<c>       short names of the key dates on the day ("S1 census; Uni closed")

Weeks are built exactly as the Calendar Dashboard's Academic_Weeks tab builds them
(dashboard/PrincipalDates.js pdAcademicWeeks_ / pdBuildWeeks_ / pdWeekLookup_), which matched the
Semester summary calendar's week numbers for 2023 to 2026; test_date_attributes.py checks the
port against the JavaScript. Main periods for the date table are wider than the sheet's
(Summer A, Summer B and Winter for Australia, owner decision 2026-12-11), so the sheet's own
main_periods in principal_dates_rules.json stay unchanged. Semesters win when periods overlap.

It also writes history/academic_period_days.csv: one row per teaching period x day, two padding weeks
either side, so a day belongs to every period it falls in (Semester 2 and October intake overlap). Columns:
Campus, TeachingPeriod, PeriodCode, AcademicYear, AcademicPeriod ("October intake 2025"), PeriodStart,
IsProvisional, WeekStart/End, WeekIndex, AcademicPhase, TeachingWeek, WeekLabel / WeekOrder (Orientation -2
.. Wk 12, Mid-sem break, Swot vac, Exams 1-3, Exams +1/+2, then to the results day), Date, DayLabel / DayOrder ("Wk 3 day 5 (Fri)"),
that period's IsCensusDate / IsResultsReleaseDate and PrincipalDates. Use it to compare a period with the
same period in other years by WeekLabel or DayOrder, as the Malaysia Academic Weeks model does.

A campus's columns are blank after its last known principal date, so unknown future days are
never reported as business days or as non-teaching. The exception: IsUniversityClosed, IsBusinessDay
and KeyDateLabel run on to the last date of the Monash holidays page, which lists the coming year first.

    python history/date_attributes.py            # writes history/date_attributes.csv
"""
from __future__ import annotations

import csv
import json
import os
import re
import sys
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import principal_dates as pd  # noqa: E402  (shared normalisation rules)

CURRENT = os.path.join(HERE, "important_dates_current.csv")
OUT = os.path.join(HERE, "date_attributes.csv")
PERIODS_OUT = os.path.join(HERE, "academic_period_days.csv")
CONFIG = os.path.join(HERE, "feeds.json")

# Campus suffix in the date table -> (campus in the feeds, principal dates feed, main periods).
CAMPUSES = {
    "AU": ("AUS", "au-principal-dates", re.compile(r"^(S1-01|S2-01|SSA-\d+|SSB-\d+|WS-\d+)$")),
    "MY": ("MY", "my-principal-dates", re.compile(r"^(S1-01|S2-01|OCT-MY-01)$")),
}
# Periods whose census, results, Allocate+ and teaching start/end are key dates (the high-volume ones).
FLAG_PERIODS = {"AU": re.compile(r"^(S1-01|S2-01)$"), "MY": re.compile(r"^(S1-01|S2-01|OCT-MY-01)$")}
# Monash holidays: the HR Google calendar and the holidays and closedown page (au-holidays), which lists
# the coming year before the principal dates page does.
HOLIDAY_FEEDS = {"AUS": {"university-holidays", "au-holidays"}, "MY": set()}
SHUTDOWN_MAX_DAYS = 21
SHORT = {"Semester 1": "S1", "Semester 2": "S2", "Summer A": "Summer A", "Summer B": "Summer B",
         "Winter": "Winter", "October intake": "Oct"}
PHASE_LABELS = {"orientation": "Orientation", "teaching": "Teaching", "break": "Mid-semester break",
                "swot": "Swot vac", "exams": "Exams", "gap": "Non-teaching"}
WEEK_LABEL = {"orientation": "Orientation", "break": "Mid-sem break", "swot": "Swot vac", "exams": "Exams",
              "gap": "Non-teaching"}
FIELDS = ["AcademicPeriod", "AcademicPhase", "AcademicWeek", "AcademicWeekIndex", "AcademicWeekLabel",
          "AcademicYear", "IsUniversityClosed", "IsBusinessDay", "IsCensusDate", "IsResultsReleaseDate",
          "IsReEnrolmentOpenDate", "IsAllocatePreferenceOpenDate", "IsKeyDate", "KeyDateLabel"]
COLUMNS = ["Date"] + [f + c for c in CAMPUSES for f in FIELDS]
REOPENS = re.compile(r"Reopens\s+[A-Za-z]+\s+(\d{1,2})\s+([A-Za-z]+)(?:\s+(\d{4}))?", re.I)


def monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def read_items(rows: list[dict], rules: dict) -> list[dict]:
    """Principal-date rows of every campus, normalised as the sheet normalises them."""
    feeds = {feed: campus for campus, feed, _ in CAMPUSES.values()}
    out = []
    for r in rows:
        if r["feed"] not in feeds:
            continue
        n = pd.normalise(r["title"], rules)
        out.append({"campus": feeds[r["feed"]], "start": date.fromisoformat(r["start"]),
                    "end": date.fromisoformat(r["end_incl"] or r["start"]), "n": n, "title": r["title"]})
    return out


# ----------------------------------------------------------------------------- academic weeks
def academic_weeks(items: list[dict], campus: str, main: re.Pattern, infer_exam_start: bool = True,
                   provisional: bool = True) -> list[dict]:
    """Port of pdAcademicWeeks_: one instance per main period code x teaching start.

    infer_exam_start (not in the sheet's code): when the page lists the end of final assessments but not
    their start, exams start the Monday after swot vac (or after teaching ends). The Malaysia page left out
    "Final assessments start: October intake" for the 2025 intake, which the sheet had shown as exam weeks.

    provisional (not in the sheet's code): a period that has started but whose end is not published yet
    (e.g. Summer A starting in November, before next year's dates are out) takes its teaching end, swot vac
    and exams from the same period a year earlier, moved by whole weeks, and is marked provisional."""
    out = []
    own = [it for it in items if it["campus"] == campus and it["n"].classified and it["n"].phase]
    codes: dict[str, str] = {}
    for it in own:
        for p in it["n"].periods:
            if p["code"] and main.search(p["code"]):
                codes[p["code"]] = p["period"]
    for code, period in codes.items():
        prev = None
        mine = sorted((it for it in own if any(p["code"] == code for p in it["n"].periods)), key=lambda it: it["start"])
        raw_starts = [it["start"] for it in mine if it["n"].phase == "teaching_start"]
        starts = [d for i, d in enumerate(raw_starts) if i == 0 or (d - raw_starts[i - 1]).days > 60]
        for i, start in enumerate(starts):
            limit = starts[i + 1] if i + 1 < len(starts) else start + timedelta(days=300)
            in_win = [it for it in mine if start - timedelta(days=28) <= it["start"] < limit]

            def first(ph, in_win=in_win, start=start):
                lo = start - timedelta(days=28) if ph == "orientation_start" else start
                return next((it["start"] for it in in_win if it["n"].phase == ph and it["start"] >= lo), None)

            inst = {"campus": campus, "code": code, "period": period, "year": start.year, "start": start,
                    "orientation": first("orientation_start"),
                    "teach_end": first("teaching_end") or first("exams_and_teaching_end"),
                    "breaks": [], "swot": None, "exams": None}
            if inst["orientation"] and inst["orientation"] >= start:
                inst["orientation"] = None
            inst["provisional"] = False
            if not inst["teach_end"]:
                if not (provisional and prev):
                    continue  # not enough of this period is known yet
                shift = timedelta(days=7 * round((monday(start) - monday(prev["start"])).days / 7))
                inst.update(teach_end=prev["teach_end"] + shift, provisional=True,
                            swot=prev["swot"] and (prev["swot"][0] + shift, prev["swot"][1] + shift),
                            exams=prev["exams"] and (prev["exams"][0] + shift, prev["exams"][1] + shift))
                inst["weeks"] = build_weeks(inst)
                out.append(inst)
                continue
            te = inst["teach_end"]
            loose = [it for it in own if not any(p["code"] for p in it["n"].periods)
                     and start <= it["start"] <= te + timedelta(days=21)]
            phase_events = [it for it in in_win if it["start"] >= start] + [
                it for it in loose
                if (it["start"] <= te if it["n"].phase.startswith("break_") else it["start"] >= te - timedelta(days=3))]
            phase_events.sort(key=lambda it: it["start"])

            def pick(ph, start=start, phase_events=phase_events):
                return next((it["start"] for it in phase_events if it["n"].phase == ph and it["start"] >= start), None)

            bs = None
            for it in phase_events:
                if it["n"].phase == "break_start":
                    bs = it["start"]
                if it["n"].phase == "break_end" and bs:
                    inst["breaks"].append((bs, it["start"]))
                    bs = None
            ss, se = pick("swot_start"), pick("swot_end")
            if ss:
                inst["swot"] = (ss, se if se and se >= ss else ss + timedelta(days=6))
            es = first("exams_start")
            ee = first("exams_end") or first("exams_and_teaching_end")
            if not es and ee and infer_exam_start:
                after = inst["swot"][1] if inst["swot"] else te
                guess = monday(after) + timedelta(days=7)
                es = guess if guess <= ee else None
            if es:
                inst["exams"] = (es, ee if ee and ee >= es else es + timedelta(days=13))
            inst["weeks"] = build_weeks(inst)
            out.append(inst)
            prev = inst
    return out


def build_weeks(inst: dict) -> list[dict]:
    """Port of pdBuildWeeks_."""
    def overlaps(a, b, iv):
        return bool(iv) and a <= iv[1] and b >= iv[0]
    last = max(d for d in (inst["teach_end"], inst["swot"] and inst["swot"][1], inst["exams"] and inst["exams"][1]) if d)
    weeks, n = [], 0
    w, idx = monday(inst["orientation"] or inst["start"]), 1
    while w <= last and idx < 60:
        w_end = w + timedelta(days=6)
        if w_end < inst["start"]:
            phase = "orientation"
        elif any(overlaps(w, w_end, b) and b[0] <= w + timedelta(days=2) for b in inst["breaks"]):
            phase = "break"
        elif w <= inst["teach_end"]:
            phase = "teaching"
        elif overlaps(w, w_end, inst["swot"]):
            phase = "swot"
        elif overlaps(w, w_end, inst["exams"]):
            phase = "exams"
        else:
            phase = "gap"
        if phase == "teaching":
            n += 1
        weeks.append({"start": w, "end": w_end, "index": idx, "phase": phase, "week_no": n if phase == "teaching" else None})
        w, idx = w + timedelta(days=7), idx + 1
    return weeks


def priority(code: str) -> int:
    """Port of pdPriority_: semesters win over terms and intakes."""
    return 0 if re.match(r"^(MI-)?S\d", code) else 1


def week_lookup(instances: list[dict]):
    """Port of pdWeekLookup_ (no preferred codes): day -> (instance, week) or None."""
    ordered = sorted(instances, key=lambda inst: (priority(inst["code"]), inst["start"]))

    def get(day: date):
        for inst in ordered:
            wk = next((x for x in inst["weeks"] if x["start"] <= day <= x["end"]), None)
            if wk:
                return inst, wk
        return None
    return get


# ----------------------------------------------------------------------------- period labels
# Week labels that line periods up across years (the Malaysia Academic Weeks model's scheme): two weeks
# before orientation, Orientation, Wk 1-12, Mid-sem break (sorted after Wk 12, because the break moves),
# Swot vac, Non-teaching, Exams 1-3, then two weeks after the last exam week.
PHASE_ORDER = {"orientation": 0, "break": 13, "swot": 14, "gap": 15}
TEACHING_PERIOD_ORDER = {"Semester 1": 1, "Semester 2": 2, "Summer A": 3, "Summer B": 4, "Winter": 5, "October intake": 3}


def label_weeks(inst: dict) -> None:
    """Adds label and order to each week of an instance (exam weeks numbered within the period)."""
    exams = 0
    for w in inst["weeks"]:
        if w["phase"] == "teaching":
            w["label"], w["order"] = f"Wk {w['week_no']}", w["week_no"]
        elif w["phase"] == "exams":
            exams += 1
            w["label"], w["order"] = f"Exams {exams}", 15 + exams
        else:
            w["label"], w["order"] = WEEK_LABEL[w["phase"]], PHASE_ORDER[w["phase"]]


AFTER_WEEKS_MAX = 6


def padded_weeks(inst: dict, through: date | None = None) -> list[dict]:
    """The period's weeks plus the two before orientation (and an Orientation slot when none is listed)
    and the two after the last week, as the Malaysia Academic Weeks model adds them. When the period's
    results come out later (usually the Monday after Exams +2), more weeks (Exams +3 ..) run to cover
    that day, up to AFTER_WEEKS_MAX."""
    weeks = inst["weeks"]
    week1 = next((w["start"] for w in weeks if w["week_no"] == 1), weeks[0]["start"])

    def extra(start, label, order, phase):
        return {"start": start, "end": start + timedelta(days=6), "index": None, "phase": phase,
                "week_no": None, "label": label, "order": order}
    before = [extra(week1 - timedelta(days=21), "Orientation -2", -2, "Before orientation"),
              extra(week1 - timedelta(days=14), "Orientation -1", -1, "Before orientation")]
    if not any(w["phase"] == "orientation" for w in weeks):
        before.append(extra(week1 - timedelta(days=7), "Orientation", 0, "Week before teaching"))
    last = weeks[-1]["start"]
    after = [extra(last + timedelta(days=7), "Exams +1", 19, "After exams"),
             extra(last + timedelta(days=14), "Exams +2", 20, "After exams")]
    while through and through > after[-1]["end"] and len(after) < AFTER_WEEKS_MAX:
        n = len(after) + 1
        after.append(extra(last + timedelta(days=7 * n), f"Exams +{n}", 18 + n, "After exams"))
    return sorted(before + weeks + after, key=lambda w: w["start"])


PERIOD_COLUMNS = ["Campus", "TeachingPeriod", "TeachingPeriodOrder", "PeriodCode", "AcademicYear", "AcademicPeriod",
                  "PeriodStart", "IsProvisional", "WeekStart", "WeekEnd", "WeekIndex", "AcademicPhase", "TeachingWeek",
                  "WeekLabel", "WeekOrder", "Date", "DayNumber", "DayLabel", "DayOrder", "IsCensusDate",
                  "IsResultsReleaseDate", "PrincipalDates"]
DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def period_days(instances: list[dict], items: list[dict], suffix: str) -> list[dict]:
    """One row per teaching period x day (padding weeks included): a day can belong to several periods."""
    out = []
    for inst in instances:
        own = [it for it in items if it["campus"] == inst["campus"] and any(p["code"] == inst["code"] for p in it["n"].periods)]
        by_day: dict[date, list] = {}
        for it in own:
            by_day.setdefault(it["start"], []).append(it["n"])
        last = inst["weeks"][-1]["start"]
        results = [it["start"] for it in own if it["n"].milestone == "Results released"
                   and last < it["start"] <= last + timedelta(days=7 * (AFTER_WEEKS_MAX + 1))]
        weeks = padded_weeks(inst, max(results) if results else None)
        period_start = next(w["start"] for w in weeks if w["order"] >= 0)
        for w in weeks:
            phase = PHASE_LABELS.get(w["phase"], w["phase"])
            for i in range(7):
                d = w["start"] + timedelta(days=i)
                ns = by_day.get(d, [])
                out.append({
                    "Campus": suffix, "TeachingPeriod": inst["period"],
                    "TeachingPeriodOrder": TEACHING_PERIOD_ORDER.get(inst["period"], 9), "PeriodCode": inst["code"],
                    "AcademicYear": inst["year"], "AcademicPeriod": f"{inst['period']} {inst['year']}",
                    "PeriodStart": period_start.isoformat(), "IsProvisional": inst["provisional"],
                    "WeekStart": w["start"].isoformat(), "WeekEnd": w["end"].isoformat(), "WeekIndex": w["index"] or "",
                    "AcademicPhase": phase, "TeachingWeek": w["week_no"] or "", "WeekLabel": w["label"],
                    "WeekOrder": w["order"], "Date": d.isoformat(), "DayNumber": i + 1,
                    "DayLabel": f"{w['label']} day {i + 1} ({DAY_NAMES[i]})", "DayOrder": w["order"] * 10 + i + 1,
                    "IsCensusDate": any(n.milestone == "Census date" for n in ns),
                    "IsResultsReleaseDate": any(n.milestone == "Results released" for n in ns),
                    "PrincipalDates": "; ".join(dict.fromkeys(n.milestone for n in ns)),
                })
    return out


# ----------------------------------------------------------------------------- key dates
def closed_days(rows: list[dict], items: list[dict], campus: str) -> set[date]:
    """University closed days: principal-date closures and the Monash holidays calendar and page. A shutdown
    runs until the day before the university reopens: either the closure says so ('University closed:
    Reopens Monday 4 January 2027') or a bare 'University closed' row starts it and a 'University reopens'
    row within SHUTDOWN_MAX_DAYS ends it (the 2023 and 2024 pages listed only the first day:
    'University closed' on 23 December 2024, 'University reopens' on 2 January 2025)."""
    out: set[date] = set()
    feeds = HOLIDAY_FEEDS[campus] | {f for c, f, _ in CAMPUSES.values() if c == campus}
    mine = [r for r in rows if r["feed"] in feeds and r["campus"] == campus]
    reopens = sorted({date.fromisoformat(r["start"]) for r in mine if re.match(r"\s*university reopens", r["title"], re.I)})
    for r in mine:
        text = f"{r['title']} {r.get('description') or ''}"
        if re.match(r"\s*university reopens", r["title"], re.I):
            continue
        holiday = r["feed"] in HOLIDAY_FEEDS[campus]
        if not holiday and not re.match(r"\s*university closed", r["title"], re.I) and not REOPENS.search(text):
            continue
        start = date.fromisoformat(r["start"])
        end = date.fromisoformat(r["end_incl"] or r["start"])
        m = REOPENS.search(text)
        if m:
            year = int(m.group(3)) if m.group(3) else start.year + (1 if start.month == 12 and m.group(2).lower().startswith("jan") else 0)
            try:
                reopen = pd_date(int(m.group(1)), m.group(2), year)
                end = max(start, reopen - timedelta(days=1))
            except ValueError:
                pass
        elif re.fullmatch(r"\s*university closed\s*", r["title"], re.I):
            nxt = next((d for d in reopens if d > start), None)
            if nxt and (nxt - start).days <= SHUTDOWN_MAX_DAYS:
                end = max(end, nxt - timedelta(days=1))
        d = start
        while d <= end:
            out.add(d)
            d += timedelta(days=1)
    return out


def pd_date(day: int, month: str, year: int) -> date:
    months = {m[:3]: i + 1 for i, m in enumerate(pd.MONTHS)}
    key = month[:3].lower()
    if key not in months:
        raise ValueError(month)
    return date(year, months[key], day)


# Day-level key dates. Chosen from Monash Connect enquiry volumes 2023-2026 (new enquiries on the day
# against the median of the same weekday in the four weeks either side): re-enrolment opening (median
# 1.9x), Allocate+ preference entry opening (1.75x), Semester 1 and 2 teaching start (1.5x) and end (1.5x),
# results release (1.5x, up to 2.4x), census (1.3x) and the university reopening after the shutdown
# (1.4x). Results and census of other periods (median 1.1x) and VTAC dates are not key dates.
KEY_MILESTONES = {
    "Census date": ("census", "{p} census"),
    "Results released": ("results", "{p} results"),
    "Re-enrolment (timely) starts": ("reenrol", "Re-enrolment opens"),
    "Allocate+ preference entry opens": ("allocate", "Allocate+ opens {p}"),
    "Teaching starts": ("teach_start", "{p} teaching starts"),
    "Teaching ends": ("teach_end", "{p} teaching ends"),
    "University reopens": ("reopens", "Uni reopens"),
}
PERIODLESS = {"reenrol", "reopens"}


def key_dates(items: list[dict], campus: str, flag_main: re.Pattern) -> dict[date, list[tuple[str, str]]]:
    """Key dates of a campus: day -> [(kind, label)]. Period milestones count only for the flag periods."""
    out: dict[date, list[tuple[str, str]]] = {}
    for it in items:
        if it["campus"] != campus or it["n"].milestone not in KEY_MILESTONES:
            continue
        kind, fmt = KEY_MILESTONES[it["n"].milestone]
        names = list(dict.fromkeys(SHORT.get(p["period"], p["period"]) for p in it["n"].periods
                                   if p["code"] and flag_main.search(p["code"])))
        if kind in PERIODLESS:
            out.setdefault(it["start"], []).append((kind, fmt))
        elif names:
            out.setdefault(it["start"], []).append((kind, fmt.format(p=" & ".join(names))))
    return out


# ----------------------------------------------------------------------------- build
def build(rows: list[dict], history_start: date, periods_out: list | None = None) -> list[dict]:
    """Rows of date_attributes.csv; the rows of academic_period_days.csv go into periods_out when given."""
    rules = pd.load_rules()
    items = read_items(rows, rules)
    per_campus = {}
    for suffix, (campus, feed, main) in CAMPUSES.items():
        known = [date.fromisoformat(r["end_incl"] or r["start"]) for r in rows if r["feed"] == feed]
        closed = closed_days(rows, items, campus)
        if known:   # a shutdown runs past the last listed date
            end = max(known)
            while end + timedelta(days=1) in closed:
                end += timedelta(days=1)
            known.append(end)
        # The holidays page lists the coming year before the principal dates do: closures and business
        # days run to its last date, the academic columns stay blank after the last principal date.
        holidays = [date.fromisoformat(r["end_incl"] or r["start"]) for r in rows
                    if r["feed"] in HOLIDAY_FEEDS[campus] and r["campus"] == campus]
        last = max(known) if known else None
        instances = academic_weeks(items, campus, main)
        for inst in instances:
            label_weeks(inst)
        per_campus[suffix] = {
            "campus": campus, "last": last, "instances": instances,
            "closures_last": max([last] + holidays) if last and holidays else last,
            "lookup": week_lookup(instances),
            "closed": closed, "keys": key_dates(items, campus, FLAG_PERIODS[suffix]),
        }
        if periods_out is not None:
            periods_out.extend(period_days(instances, items, suffix))
    last = max((c["closures_last"] for c in per_campus.values() if c["closures_last"]), default=history_start)
    out, d = [], history_start
    while d <= last:
        row = {"Date": d.isoformat()}
        for suffix, c in per_campus.items():
            vals = dict.fromkeys(FIELDS, "")
            if c["last"] and d <= c["last"]:
                hit = c["lookup"](d)
                phase = "gap"
                if hit:
                    inst, wk = hit
                    phase = wk["phase"]
                    short = SHORT.get(inst["period"], inst["period"])
                    vals.update(AcademicPeriod=inst["period"], AcademicYear=inst["year"],
                                AcademicWeekIndex=wk["index"], AcademicWeek=wk["week_no"] or "",
                                AcademicWeekLabel=f"{short} {wk['label']}")
                vals["AcademicPhase"] = PHASE_LABELS[phase]
                closed = d in c["closed"]
                keys = c["keys"].get(d, [])
                vals.update(IsUniversityClosed=closed, IsBusinessDay=d.weekday() < 5 and not closed,
                            IsCensusDate=any(k == "census" for k, _ in keys),
                            IsResultsReleaseDate=any(k == "results" for k, _ in keys),
                            IsReEnrolmentOpenDate=any(k == "reenrol" for k, _ in keys),
                            IsAllocatePreferenceOpenDate=any(k == "allocate" for k, _ in keys),
                            IsKeyDate=bool(keys),
                            KeyDateLabel="; ".join(dict.fromkeys([lbl for _, lbl in keys] + (["Uni closed"] if closed else []))))
            elif c["closures_last"] and d <= c["closures_last"]:
                closed = d in c["closed"]
                vals.update(IsUniversityClosed=closed, IsBusinessDay=d.weekday() < 5 and not closed,
                            KeyDateLabel="Uni closed" if closed else "")
            row.update({f + suffix: v for f, v in vals.items()})
        out.append(row)
        d += timedelta(days=1)
    return out


def write(rows: list[dict], path: str = OUT, columns: list[str] = COLUMNS) -> None:
    tmp = path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({k: ("true" if v is True else "false" if v is False else v) for k, v in r.items()})
    os.replace(tmp, path)


def main() -> int:
    with open(CURRENT, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    with open(CONFIG, encoding="utf-8") as f:
        start = date.fromisoformat(json.load(f)["history_start"])
    periods: list[dict] = []
    out = build(rows, start, periods)
    write(out)
    periods.sort(key=lambda r: (r["Campus"], r["TeachingPeriodOrder"], r["AcademicYear"], r["Date"]))
    write(periods, PERIODS_OUT, PERIOD_COLUMNS)
    print(f"date_attributes.csv: {len(out)} days, {out[0]['Date']} to {out[-1]['Date']}; "
          f"academic_period_days.csv: {len(periods)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
