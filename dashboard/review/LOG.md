# Important dates review log

Newest first. Each entry: date, the snapshot commit reviewed, what changed in
`dashboard/important_dates_rules.json`, and anything that needs the user (suggested themes, a
Days forward change, a normaliser pull request).

## 2026-12-24: snapshot 1fb28ee (dated 2026-12-23)

No rules changes (43 decisions, all applied, none unused; events 1169, flags 63). Worklist unchanged at 32 items; `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

Needs a source: items 1-32 as in the 2026-12-23 entry. Items 22 and 32 have closings after `window_end` (2027-12-23); a Days forward of about 450 would be needed.

## 2026-12-23: snapshot 2139534 (dated 2026-12-22)

No rules changes (43 decisions, all applied, none unused; events 1169, flags 63). Only `window_end` (2027-12-22) changed since 622332d; Worklist unchanged at 32 items. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

Needs a source: items 1-32 as in the 2026-12-22 entry (partners not in the repo's sources or the snapshot; official pages blocked). Items 22 and 32 have closings after `window_end`; a Days forward of about 450 would be needed.

## 2026-12-22: snapshot 622332d (dated 2026-12-21)

No rules changes (43 decisions, all applied, none unused; events 1169, flags 63). Worklist unchanged at 32 items; `review_check.js` shows no PROBLEM lines. Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

Needs a source: items 1-32 as in the 2026-12-21 and 2026-12-20 entries (partners not in the repo's sources or the snapshot; official pages blocked). Items 22 (AUS 2026-11-01 scholarships Round 2 open) and 32 (MY 2027-12-20 mid-semester break start) have their closings after `window_end`; a Days forward of about 450 would be needed.

## 2026-12-21: snapshot of 2026-12-20 (dated 2026-12-20)

No rules changes (43 decisions, all applied, none unused; events 1169, flags 63). Only `window_end` (2027-12-20) changed; Worklist 31 -> 32. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` not re-run (rules file unchanged). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

Needs a source: items 1-31 as in the 2026-12-20 entry. New: MY 2027-12-20 Mid-semester break starts: October intake (OCT-MY-01): the matching "ends" falls after `window_end` (2027-12-20) and the sync does not store it; a Days forward of about 450 would be needed. Not added (prior years' break ends were 4 days after start, but that is not proven for 2027).

## 2026-12-20: snapshot 56a76a6 (dated 2026-12-19)

Rules: 2 `standalone` patterns and 1 `theme_rules` entry (no new decisions; 43 applied, none unused). Events 1167 (window_end 2027-12-19 added a year of dates). The three MY "Last day to RSVP" rows (2027-02-07 April round; 2027-08-08 October round; 2027-09-05 November round) are deadlines, not ceremony starts: `^Graduation ceremonies start: Last day to RSVP` and `^Last day to RSVP` are standalone and `\\bRSVP\\b` maps to Graduations. Worklist 33 -> 31; `review_check.js` no PROBLEM lines; `test_important_dates.js` passes. Suggest a normaliser fix: "Last day to RSVP" is being labelled "Graduation ceremonies start" (no PR opened).

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

Needs a source (remaining 31 Worklist items; same as 2026-12-18 plus new ones from the longer window):
- Items 1-26 as in the 2026-12-18 entry (openings/closings not in backfill, .ics feeds or snapshot); 2026-11-01 AUS scholarships Round 2/2026 open is `closing-may-be-after-window`.
- New: MY 2026-11-28 Re-enrolment (late) starts: the only end (2026-12-11) already closes the 2026-12-08 start, so no proven partner. MY 2027-01-29 Teaching ends Summer A and 2027-02-05 Summer B: starts absent. MY 2027-10-25 Teaching starts October intake and 2027-10-29 FY-32 ends: partners beyond window or labelled differently, not proven.

## 2026-12-18: snapshot b6b22d2 (dated 2026-12-18)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Only `window_end` (2027-12-18) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-12-13 to 2026-12-17 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs ends 2026-12-11 unresolved). The 22 `possible-cross-campus-duplicate` flags are unchanged (user to decide on `merge`). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-12-17: snapshot 2ed64c4 (dated 2026-12-17)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Only `window_end` (2027-12-17) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-12-13 and 2026-12-16 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 unresolved). The 22 `possible-cross-campus-duplicate` flags are unchanged (user to decide on `merge`). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-12-16: snapshot e67a20e (dated 2026-12-16)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Only `window_end` (2027-12-16) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-12-13 and 2026-12-15 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 unresolved). The 22 `possible-cross-campus-duplicate` flags are unchanged (user to decide on `merge`). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-12-15: snapshot 0b4a118 (dated 2026-12-15)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Only `window_end` (2027-12-15) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-12-13 and 2026-12-09 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 unresolved). The 22 `possible-cross-campus-duplicate` flags are still academic AUS/MY same-date rows (probably the same event; user to decide on `merge`). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-12-14: snapshot bdd0141 (dated 2026-12-14)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Only `window_end` (2027-12-14) changed since 4d51e4d. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-12-13 entry (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 unresolved). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-13: snapshot 4d51e4d (dated 2026-12-13)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Since c4e3905 only `window_end` (2027-12-13) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist is the same 27 items as 2026-12-09 (items under **Needs a source**; 2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: partly reachable this run.** monash.edu direct is still HTTP 403, but web.archive.org now answers (HTTP 200) for the AUS principal dates page: current copy (last updated Oct 2026) and copies from 2023-03, 2023-09, 2025-03 and 2025-12 (the 2024-12 copy returned 403). I searched them for every Worklist item. Nothing new could be added or paired:
- The pages list the same one-sided dates as the snapshot. For example Allocate+ adjustment opens: Summer B 2026-10-05 (page has only the NOV12 close on 2026-12-08, which is not stated to cover Summer B), Allocate+ adjustment opens NOV12 2025-09-15 (no close on the 2025 copies), Graduate research scholarships open Round 1/2026 2026-09-01 and Round 2/2026 2026-11-01 (no matching closes; the page's round labels look inconsistent), Graduation ceremonies start December round 2025-12-08 (no end on the 2025-12 copy), Teaching ends Monash Online 6 2026-11-27 (no matching start).
- AUS Re-enrolment (late) 2026-12-08 to 2026-12-11 is confirmed by the current page. The MY 2026-11-28 late start is not on the AUS page, so it is still unresolved (needs the Malaysia principal dates page, not tried via Wayback).
- Not tried: Malaysia and Indonesia principal dates pages on Wayback, and older archive copies (2023-2024 items 1-14).

### Needs a source
Unchanged from 2026-12-09: all 27 Worklist items. Looked in: snapshot, backfill CSVs, .ics feeds, and the Wayback copies listed above.

## 2026-12-12: snapshot c4e3905 (dated 2026-12-12)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Since 46a9f08 only `window_end` (2027-12-12) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 and 2026-12-09 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 still unresolved). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-11: snapshot 46a9f08 (dated 2026-12-11)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Since 0364fee only `window_end` (2027-12-11) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 and 2026-12-09 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 still unresolved). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-10: snapshot 0364fee (dated 2026-12-10)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). Since aed1875 only `window_end` (2027-12-10) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 and 2026-12-09 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed; MY Re-enrolment (late) starts 2026-11-28 vs 2026-12-08 still unresolved). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-12-09: snapshot aed1875 (dated 2026-12-09)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 57). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist is 27 items: the 26 under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed), plus one new:
- MY 2026-11-28 Re-enrolment (late) starts: the MY feed now also lists a late start on 2026-12-08 (same as AUS), and both MY starts compete for the one end on 2026-12-11. Which is correct is not provable from the snapshot or repo; pairing either would be a guess. Needs a source (MY principal dates page; not reachable). Likely a stale 11-28 entry in the Malaysia feed if the 12-08 date is confirmed.

Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org not tried successfully in earlier runs (curl 000). Nothing was added.

## 2026-12-08: snapshot 108ebcb (dated 2026-12-08)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since 05106bd only `window_end` (2027-12-08) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-07: snapshot 05106bd (dated 2026-12-07)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Only `window_end` (2027-12-07) changed since 9edba2b. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-06: snapshot 9edba2b (dated 2026-12-06)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since ced87a2 only `window_end` (2027-12-06) changed. `review_check.js` shows no PROBLEM lines. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-05: snapshot ced87a2 (dated 2026-12-05)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since e048e0c only `window_end` (2027-12-05) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-04: snapshot e048e0c (dated 2026-12-04)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since e00c20c only `window_end` (2027-12-04) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu, monash.edu.my and monash.edu/indonesia HTTP 403; web.archive.org tunnel closed. Nothing was added. Please allow these domains if you want the openings/closings filled from the official pages.

## 2026-12-03: snapshot e00c20c (dated 2026-12-03)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since c9c9536 only `window_end` (2027-12-03) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-02: snapshot c9c9536 (dated 2026-12-02)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since 5941895 only `window_end` (2027-12-02) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-12-01: snapshot 5941895 (dated 2026-12-01)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since 013c06a only `window_end` (2027-12-01) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed. Nothing was added.

## 2026-11-30: snapshot 013c06a (dated 2026-11-30)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since 5661984 only `window_end` (2027-11-30) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-11-29: snapshot 5661984 (dated 2026-11-29)

No rules changes. The only change since 8f647eb is `window_end` (2027-11-28 -> 2027-11-29); events 1076, flags 56, 43 decisions all applied, none unused. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-11-28: snapshot 8f647eb (dated 2026-11-28)

No rules changes (43 decisions, all applied, none unused; events 1076, flags 56). Since fc04d93 one source change: the Australian principal dates moved Re-enrolment (timely) ends from 2026-11-27 to 2026-12-07 and Re-enrolment (late) starts from 2026-11-28 to 2026-12-08, so AUS and MY re-enrolment are now separate periods (AUS 10-12 to 12-07, late 12-08 to 12-11; MY unchanged). Both are complete periods with no flags; nothing to decide (the MY dates are listed separately in the MY feed, so the AUS/MY difference is the source's, not a wrong pairing). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-11-25: snapshot fc04d93 (dated 2026-11-25)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Only `status.json` changed since the 2026-11-24 review; no new, removed or changed events. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu, monash.edu.my and monash.edu/indonesia HTTP 403; web.archive.org tunnel closed. Nothing was added.

## 2026-11-24: snapshot 5c209d7 (dated 2026-11-24, no newer snapshot)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Snapshot unchanged since the 2026-11-23 review. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-11-23: snapshot 5c209d7 (dated 2026-11-24)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Since 5b56144 only `window_end` (2027-11-24) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (no partner provable from the snapshot, `backfill/*.csv` or the .ics feeds; 2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-11-22: snapshot 5b56144 (dated 2026-11-23)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Since 6214e0c only `window_end` (2027-11-23) changed, plus one flag: the NOV12 2026-11-23 "Teaching starts" no longer carries `closing-may-be-after-window`. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (no partner provable from the snapshot, `backfill/*.csv` or the .ics feeds). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-11-21: snapshot 6214e0c (dated 2026-11-22)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Since 85ca7ff only `window_end` (2027-11-22) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org curl 000. Nothing was added.

## 2026-11-20: snapshot 85ca7ff (dated 2026-11-21)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Since cdcdaf3 only `window_end` (2027-11-21) changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-11-19: snapshot cdcdaf3 (dated 2026-11-20)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Since 09d0b02 only `window_end` (2027-11-20) and one trivial events.json line changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-18 entries (2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-11-18 (second run): snapshot 09d0b02 (dated 2026-11-19)

No rules changes (43 decisions, all applied, none unused; events 1074, flags 56). Since d545ec4 only `window_end` and one trivial events.json line changed. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The 26 Worklist items remain under **Needs a source** exactly as in the 2026-11-16/17 entries (no partner provable from the snapshot, `backfill/*.csv` or the .ics feeds; 2 are `closing-may-be-after-window`, Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my HTTP 403; web.archive.org tunnel closed (curl 000). Nothing was added.

## 2026-11-18: user decision on NOV12 teaching

1 add + 1 exclude (43 decisions, all applied). Per the user, NOV12 teaching is one bar: added AUS 2025-11-03..2026-02-13 "Teaching: November intake (NOV12)" (source: Wayback capture of the principal dates page, see the rule) and excluded the lone 2025-11-03 opening. It is added whole rather than paired because the 13 Feb 2026 closing is shared with the Final assessments period, which a pair would have broken. Worklist item 16 resolved (26 left); opening-without-closing 14 -> 13. `review_check.js` no PROBLEM lines; tests pass.

## 2026-11-17: snapshot f45cb6b (dated 2026-11-17, unchanged since the last review)

No rules changes (41 decisions, all applied, none unused; events 1074, flags 57). Snapshot is the same commit as the 2026-11-16 entry. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-10-20 (second run) entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable today.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000; it answered on 2026-11-16, so it is intermittent). Nothing new could be read, so nothing was added.

## 2026-11-16: snapshot f45cb6b (dated 2026-11-17)

No rules changes (41 decisions, all applied, none unused; events 1074, flags 57). Only `window_end` moved (2027-11-17); events.json is identical to a326662. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-10-20 (second run) entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: partly reachable now.** monash.edu is still HTTP 403, but web.archive.org now answers (HTTP 200). Please keep web.archive.org allowed; monash.edu and monash.edu.my would still help.
- Wayback capture `web/2025/.../students/admin/dates/principal-dates` lists the 2025-26 year. It confirms the 2025-11-03 "Teaching starts: November intake (NOV12)" and the 2026-02-13 "Final assessment and teaching periods end: ... NOV12 2025 ...", but that closing is already the end of the Final assessments periods (same listing key), so it is not paired again here (item 16 left as is; a user decision whether Gantt should show NOV12 teaching as Nov 3 to Feb 13).
- Same capture: Graduate research scholarships "open Round 1/2026 (international)" 1 Sep and "open Round 2/2026 (domestic)" 1 Nov have no closing on the page (it covers one year; the next closings fall in 2027). Items 20 and 23 stay unresolved.
- Capture `web/2026/` (2026-10-27) has no date listings ("Content cannot be accessed"), so the 2026-27 closings for items 19, 21, 24-27 and the other open rows are not provable from it. Nothing was added.

## 2026-11-15: snapshot a326662 (dated 2026-11-16)

No rules changes (41 decisions, all applied, none unused; events 1074, flags 57). Only `window_end` moved (2027-11-16); events.json is unchanged. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-10-20 (second run) entry: no partner is provable from the snapshot, `backfill/*.csv` or the .ics feeds (candidates are other campuses, intakes or rounds). 2 are `closing-may-be-after-window` (Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-14: snapshot b1c716a (dated 2026-11-15)

No rules changes (41 decisions, all applied, none unused; events 1074, flags 57). Only `window_end` moved (2027-11-15); events.json is identical to 99b5e21. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain under **Needs a source** exactly as in the 2026-10-20 (second run) entry: no partner is provable from the snapshot, `backfill/*.csv` or the .ics feeds. 2 are `closing-may-be-after-window` (Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-13: snapshot 99b5e21 (dated 2026-11-14)

No rules changes (41 decisions, all applied, none unused; events 1074, flags 57). Only change since 5a07835: MY 2026-12-18 "Deferred and supplementary assessment timetable published: Semester 2 (S2-01)" now merges with the AUS event (AUS,MY; Assessments, correct). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. All 27 Worklist items remain under **Needs a source** exactly as in the previous entry: re-checked the candidate partners, none is proven (other campuses, intakes or rounds). 2 are `closing-may-be-after-window` (Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-12: snapshot 5a07835 (dated 2026-11-13)

No rules changes (41 decisions, all applied, none unused; events 1074, flags 57). Changes since 8a385de: AUS "Course transfer applications: Semester 1 (S1-01)" closing moved 2026-11-16 -> 2026-11-17 (source update, still one period, Course transfers); one new MY event 2027-01-18 "Deferred and supplementary assessment timetable published: Semester 2 (S2-01)" (Assessments, correct). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain; none has a partner provable from the snapshot, `backfill/*.csv` or the .ics feeds (listed candidates are other campuses/intakes/rounds, not proven), so all stay under **Needs a source** as in the 2026-10-20 (second run) entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-11: snapshot 8a385de (dated 2026-11-12)

No rules changes (41 decisions, all applied, none unused; events 1073, flags 57). Only `window_end` moved (2027-11-12); events.json is identical to the previous snapshot. `review_check.js` shows no PROBLEM lines. The same 27 Worklist items remain; none has a partner provable from the snapshot, `backfill/*.csv` or the .ics feeds (the listed candidates are other campuses/intakes/rounds, not proven), so all stay under **Needs a source** as in the 2026-10-20 (second run) entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed).

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed. Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-10: snapshot 1760c4c (dated 2026-11-11)

No rules changes (41 decisions, all applied, none unused; events 1073, flags 57). Only `window_end` moved (2027-11-11); events.json is identical to 62eb2e6. `review_check.js` shows no PROBLEM lines. The same 27 Worklist items remain; none has a partner provable from the snapshot, `backfill/*.csv` or the .ics feeds, so all stay under **Needs a source** as listed in the 2026-10-20 (second run) entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed).

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org tunnel closed (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-09: snapshot 62eb2e6 (dated 2026-11-10)

No rules changes (41 decisions, all applied, none unused; events 1073, flags 57). Only `window_end` moved (2027-11-10); events.json is identical to 9880663. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain; none has a partner provable from the snapshot, `backfill/*.csv` or the .ics feeds, so all stay under **Needs a source** as listed in the 2026-10-20 entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed).

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org no connection (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-08: snapshot 9880663 (dated 2026-11-09)

No rules changes (41 decisions, all applied, none unused; events 1073, flags 57). Only `window_end` moved (2027-11-09); events.json is identical to c70bbf8. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. The same 27 Worklist items remain; none has a partner provable from the snapshot, `backfill/*.csv` or the .ics feeds, so all stay under **Needs a source** as listed in the 2026-10-20 entry (2 are `closing-may-be-after-window`; Days forward of about 450 needed).

**Official pages: not reachable.** monash.edu HTTP 403; web.archive.org no connection (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-07: snapshot c70bbf8 (dated 2026-11-07)

No rules changes; same snapshot as the 2026-11-06 entry (41 decisions applied, none unused; events 1073, flags 57). `review_check.js` shows no PROBLEM lines and no new/removed events; `test_important_dates.js` passes. Worklist is the same 27 items, none with a partner provable from the repo, so all stay under **Needs a source** as listed earlier. Official pages still not reachable (monash.edu HTTP 403; web.archive.org tunnel closed). Normaliser: no pull request needed.

## 2026-11-06: snapshot c70bbf8 (dated 2026-11-07)

No rules changes (41 decisions, all applied, none unused; events 1073, flags 57). Nothing new since the last entry. `review_check.js` shows no PROBLEM lines, no new/removed events and no theme or campus changes; `test_important_dates.js` passes. Worklist has the same 27 items as the 2026-11-05 entry; none has a partner provable from the snapshot, `backfill/*.csv` or the .ics feeds, so all stay under **Needs a source** exactly as listed in the 2026-10-31 and 2026-11-03 entries. 2 are `closing-may-be-after-window` (Days forward about 450). Normaliser: no pull request needed.

**Official pages: not reachable.** monash.edu and monash.edu.my return HTTP 403; web.archive.org closes the tunnel (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

## 2026-11-05: snapshot b603343 (second review, snapshot dated 2026-11-05)

No rules changes (41 decisions, all applied, none unused; events 1073, flags 57). Nothing new since the last entry. `review_check.js` shows no PROBLEM lines, no new/removed events and no theme or campus changes; `test_important_dates.js` passes. The Worklist has 27 items, the same set already listed under "Needs a source" in the 2026-10-20 entry above (no partner in the snapshot, `backfill/*.csv` or the .ics feeds; candidates shown are other intakes/campuses with different labels, so not proven). Nothing was paired, unpaired or excluded.

**Official pages: not reachable.** monash.edu and monash.edu.my return HTTP 403; web.archive.org gives no connection (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org so openings/closings can be added with sources.

Still needing a source: all 27 Worklist items (teaching ends/starts 2023-2026, Allocate+ opens/closes, scholarship rounds, graduation ceremonies start AUS 2025-12-08 and ID 2026-11-21, MY 2024-12-31 late re-enrolment end, MY 2025-02-14 final assessments). 2 are `closing-may-be-after-window` (Days forward of about 450 needed).

## 2026-11-04: snapshot b603343

No rules changes (41 decisions, all applied, none unused). One new event since 0cc85df (1072 -> 1073): AUS 2026-12-18 "Deferred and supplementary assessment timetable published: Semester 2 (S1-02)", it entered with the rolling window (window_end 2027-11-05); theme and title look right. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Flags 57 as before.

**Official pages: not reachable.** monash.edu returns HTTP 403; web.archive.org gives no connection (curl 000). Please allow monash.edu, monash.edu.my and web.archive.org.

Worklist (27 items) is identical to the 2026-11-03 entry. No partner is provable from the snapshot candidates, `backfill/*.csv` or the .ics feeds, so every item stays under **Needs a source** exactly as listed in the 2026-10-31 entry. 2 `closing-may-be-after-window` rows (AUS 2026-11-01 scholarship Round 2/2026 and one other) would need Days forward of about 450. Normaliser: no pull request needed.

## 2026-11-03: snapshot 0cc85df

No rules changes (41 decisions, all applied, none unused). Events unchanged since 4654bc5 (only status.json differs); no new events, theme or campus changes. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Flags 57 as before.

**Official pages: not reachable.** monash.edu and monash.edu.my return HTTP 403; web.archive.org gives no connection (curl 000). Nothing could be added. Please allow monash.edu, monash.edu.my and web.archive.org.

Worklist (27) all remain under "Needs a source"; the repo's backfill/*.csv, .ics feeds and snapshot hold no proven partner, and the candidate partners listed are other intakes/rounds/campuses (not proven):
- Closings with opening missing: MY 2023-01-20, AUS 2023-01-27, AUS 2024-01-24 teaching ends (Oct/Nov intake); AUS 2023-01-27 Allocate+ preference closes S1 (MY 2023-01-06 open is another campus, different date); AUS 2023-03-31 / 2023-05-31 scholarship closes (2023 openings absent); MY 2024-12-31 re-enrolment (late) ends (conflicts with 12-13 end); MY 2025-02-14 final assessments end; AUS 2025-02-14, 2025-05-30, 2026-05-29 teaching ends; AUS 2026-11-27 MO-TP6 ends.
- Openings with closing missing: Allocate+ adjustment AUS 2024-10-07, 2025-09-15, 2026-10-05; AUS 2024-11-14 orientation NOV12; AUS 2024-11-18, 2025-11-03, 2026-11-02, 2026-11-23 teaching starts; AUS 2024-12-23 mid-semester break NOV12; AUS 2026-07-27 teaching starts; AUS 2025-12-08 and ID 2026-11-21 graduation ceremonies; AUS 2026-09-01 scholarship Round 1/2026 (close Mar 2027 beyond window); MY 2026-10-30 FY-32 ends (start absent).
- `closing-may-be-after-window`: AUS 2026-11-01 scholarship Round 2/2026 and one other; Days forward of about 450 would be needed.

Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); academic AUS/MY same-date duplicates (different intake labels). Normaliser: no pull request needed.

## 2026-11-02: snapshot 4654bc5

No rules changes (41 decisions, all applied, none unused). Events 1072 -> 1072; no new events, theme or campus changes. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Flags 57 as before.

**Official pages: not reachable this run.** monash.edu and monash.edu.my return HTTP 403; web.archive.org gives no connection (curl 000). Nothing could be added. Please allow monash.edu, monash.edu.my and web.archive.org.

Worklist (27 items) is identical to the 2026-10-31 / 2026-11-01 entries. No partner is provable from the snapshot candidates, `backfill/*.csv` or the .ics feeds, so every item stays under **Needs a source** exactly as listed in the 2026-10-31 entry (looked in: snapshot candidates, backfill, feeds, official pages as above). Items 20 and 23 (scholarship openings) and the other `closing-may-be-after-window` rows would need Days forward about 450. Normaliser: no pull request needed.

## 2026-11-01: snapshot 2552bbb

No rules changes (41 decisions, all applied, none unused). Events 1072 -> 1072; no new events, theme or campus changes. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Flags 57 as before.

**Official pages: not reachable this run.** monash.edu returns HTTP 403; web.archive.org gives no connection. Nothing could be added.

Worklist (27 items) is identical to the 2026-10-31 entry; no partner is provable from the snapshot, `backfill/*.csv` or the .ics feeds, so all stay under **Needs a source** exactly as listed there (looked in: snapshot candidates, backfill, feeds, official pages as above). Item 23 and the scholarship openings (20) need Days forward about 450. Normaliser: no pull request needed. User: please keep web.archive.org and monash.edu allowed.

## 2026-10-31: snapshot 80c5c94

No rules changes (41 decisions, all applied, none unused). Events 1072 -> 1072 since the last review; no new events, theme or campus changes. `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Flags 57: closing-without-opening 13, opening-without-closing 14, possible-cross-campus-duplicate 22, theme-other 8 (daylight saving), closing-may-be-after-window 3.

**Official pages: not reachable this run.** monash.edu and monash.edu.my return HTTP 403; web.archive.org resets the connection (curl error 35 / tunnel closed), although it worked on 2026-10-30. Nothing could be added from them.

Worklist (27 items) is the same set as the 2026-10-30 entry; none has a partner provable from `backfill/*.csv`, the .ics feeds or the snapshot, so all stay under **Needs a source** (looked in: the snapshot candidate partners, backfill CSVs, feeds, official pages as above):
- Closings with the opening missing (pre-dates sources or not published): items 1, 3, 4, 5, 6, 12, 13, 14, 18, 22, 27 (MY/AUS teaching ends 2023-01-20, 2023-01-27, 2024-01-24, 2025-02-14, 2025-05-30, 2026-05-29, 2026-10-30, 2026-11-27; AUS scholarships close 2023-03-31 and 2023-05-31; MY final assessments end 2025-02-14), item 2 (AUS Allocate+ preference entry closes S1 2023-01-27; MY opens 2023-01-06 is another campus), item 11 (MY re-enrolment late ends 2024-12-31; conflicts with the paired 2024-11-30 to 2024-12-13).
- Openings with the closing missing: items 7, 15, 21 (AUS Allocate+ adjustment opens Summer B 2024-10-07 and 2026-10-05, NOV12 2025-09-15), 8, 9, 10, 16, 24, 26 (AUS NOV12/Summer A orientation, teaching starts and mid-semester break), 19 (AUS teaching starts S2 variants 2026-07-27), 17, 25 (graduation ceremonies start AUS December round 2025-12-08, ID November round 2026-11-21), 20, 23 (scholarships Round 1/2026 and Round 2/2026 open; closings in 2027, 23 is `closing-may-be-after-window`, Days forward about 450 would be needed).

Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); academic AUS/MY same-date duplicates with different intake labels. Normaliser: no pull request needed. User: please keep web.archive.org allowed; it is the only route to the missing openings and closings.

## 2026-10-30 (second run): snapshot 6c7b267

12 new decisions (29 -> 41 applied, none unused): 2 `pair`, 1 `add` + 1 `exclude`, 8 `separate`. Events 1074 -> 1072; flags 75 -> 61 (cross-campus-duplicate 37 -> 22, opening-without-closing 17 -> 14, closing-without-opening 13). Worklist 30 -> 27. `review_check.js` has no PROBLEM lines; `test_important_dates.js` passes.

**Official pages: web.archive.org is now reachable** (copies of monash.edu/students/admin/dates/principal-dates for 2023, 2024, 2025, 2026 read). monash.edu itself and the Malaysia/Indonesia pages directly still return HTTP 403 (the Wayback copy of the Malaysia page had no usable content).
- `pair`: AUS Allocate+ adjustment NOV12 2024-09-16 to 2024-12-10, and 2026-09-14 to 2026-12-08. The page opens it for "NOV12 and Summer A/B" and closes it for NOV12.
- `add` (period 2024-04-05 to 2024-08-31) + `exclude` of the lone opening: AUS graduate research scholarships Round 3/2024. The archived 2024 page lists "Sat 31 Aug: close Round 3/2024"; the Google calendar lacks it. Source URL in the decision. (A `pair` cannot reference an added date, hence a whole-period `add`.)
- `separate` (8): same date, different intakes/rounds: NOV12 vs October intake (final assessment timetable 2023-01-16 and 2024-01-08, enrolment starts 2023-07-31 and 2024-07-31, census 2023-12-07 incl. withdraw-no-record, 2025-12-02) and ID vs MY November graduation applications 2026-01-16.

Needs a source (row: what is missing, where I looked; archived principal dates pages 2023-2026 and the repo feeds/backfill):
- AUS 2025-12-08 grad ceremonies start December round: the 2025 page itself has no "ceremonies end" row. ID 2026-11-21 ceremonies start November round: end not published (MY 2026-11-29 is another campus's round).
- Teaching ends with 2022 openings (pre-date the pages I could reach): MY 2023-01-20, AUS 2023-01-27, AUS 2024-01-24; AUS 2023-03-31 and 2023-05-31 scholarship closes (openings in 2022); AUS 2023-01-27 Allocate+ preference closes S1 (opening not on the 2023 page).
- AUS 2024-10-07 and 2026-10-05 Allocate+ adjustment opens Summer B (SSB-01) and 2025-09-15 NOV12: no closing for that label on the pages (2026 page lists only "opens Summer B (SSB-01) 2027" on 5 Oct).
- AUS 2024-11-14 Orientation starts NOV12, 2024-11-18 and 2025-11-03 and 2026-11-23 teaching starts NOV12, 2024-12-23 mid-semester break NOV12, 2026-11-02 Summer A teaching start: no matching "ends" row. (The 2026 page shows NOV12 2025 ends in "Final assessments and teaching periods end 13 Feb 2026", but I did not pair it as a teaching end; user's call.)
- MY 2024-12-31 re-enrolment (late) ends conflicts with 2024-12-13 pairing; MY 2025-02-14 final assessments and teaching end (Oct intake): start absent; AUS 2025-02-14 Summer A/B, 2025-05-30 and 2026-05-29 SS-S1-01 ends, 2026-07-27 S2-SS-02 start, MY 2026-10-30 FY-32 ends, AUS 2026-11-27 MO-TP6 ends: partner with the same label not on the pages. The 2026 page has a bare row "Mon 19 Oct: Monash Online 6 (MO-TP6-01)" with no wording, so I did not use it.
- AUS 2026-09-01 and 2026-11-01 scholarship opens: closings (Mar/May 2027) beyond what is published; a Days forward of about 450 would be needed for the 4 `closing-may-be-after-window` rows.

Left: 22 `possible-cross-campus-duplicate` flags are AUS vs MY rows on the same date where MY has no intake label (Orientation, mid-semester break, rescheduled deferred assessments, census, S2 labels); probably the same event but I did not merge without proof. User to decide whether to `merge` these. Daylight saving `theme-other` (8) unchanged. Normaliser: no pull request needed.

## 2026-10-30: snapshot 19f84dc

No rules changes. events.json is identical to a7ca065 (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates, monash.edu.my and monash.edu/indonesia HTTP 403; web.archive.org tunnel closed). Please allow monash.edu, monash.edu.my and web.archive.org. Normaliser: no pull request needed.

## 2026-10-29: snapshot a7ca065

No rules changes. events.json is identical to b1379c0 (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates HTTP 403; web.archive.org tunnel closed). Please allow monash.edu, monash.edu.my and web.archive.org. Normaliser: no pull request needed.

## 2026-10-28: snapshot b1379c0

No rules changes. events.json is identical to f7f6dc9 (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates HTTP 403; web.archive.org tunnel closed). Please allow monash.edu, monash.edu.my and web.archive.org. Normaliser: no pull request needed.

## 2026-10-27: snapshot f7f6dc9

No rules changes. events.json is identical to 22e84c2 (only status.json changed; 29 decisions all applied, none unused; 1074 events). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates HTTP 403; web.archive.org tunnel closed). Please allow monash.edu, monash.edu.my and web.archive.org. Normaliser: no pull request needed.

## 2026-10-26: snapshot 22e84c2

No rules changes. events.json is identical to 52be268 (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates HTTP 403; web.archive.org unreachable). Please allow monash.edu, monash.edu.my and web.archive.org. Normaliser: no pull request needed.

## 2026-10-24: snapshot 52be268

No rules changes. events.json is identical to 92e07ab (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines and no new events, theme or campus changes; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates and monash.edu/indonesia HTTP 403 Cloudflare challenge; web.archive.org closes the tunnel). Please allow monash.edu, monash.edu.my and web.archive.org.
Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); 37 `possible-cross-campus-duplicate` are academic AUS/MY same-date rows with different intake labels. Normaliser: no pull request needed.

## 2026-10-23: snapshot 92e07ab

No rules changes. events.json is identical to 580cdb6 (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines and no new events, theme or campus changes; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates, monash.edu.my and monash.edu/indonesia HTTP 403; web.archive.org closes the tunnel). Please allow monash.edu, monash.edu.my and web.archive.org.
Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); 37 `possible-cross-campus-duplicate` are academic AUS/MY same-date rows with different intake labels. Normaliser: no pull request needed.

## 2026-10-22: snapshot 580cdb6

No rules changes. events.json is identical to dafce7f (only status.json changed; 29 decisions all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines and no new events, theme or campus changes; `test_important_dates.js` passes. Worklist: the same 30 items; none has a provable partner, so all stay under "Needs a source" as listed in the 2026-10-20 third-run entry.
Official pages: **still not reachable** (monash.edu principal-dates HTTP 403; web.archive.org closes the tunnel). Please allow monash.edu, monash.edu.my and web.archive.org.
Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); 37 `possible-cross-campus-duplicate` are academic AUS/MY same-date rows with different intake labels. Normaliser: no pull request needed.

## 2026-10-21 (second run): snapshot dafce7f

No rules changes. Snapshot events.json is identical to 6204594 (only status.json changed; 29 decisions all applied, none unused; 1074 events). `review_check.js` shows no PROBLEM lines and no new events, theme or campus changes; `test_important_dates.js` passes. Worklist: the same 30 items as the previous entry, none with a provable partner, so all stay under "Needs a source" as listed in the third-run entry of 2026-10-20.
Official pages: **still not reachable** (monash.edu principal-dates HTTP 403; web.archive.org closes the tunnel). Please allow monash.edu, monash.edu.my and web.archive.org.
Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); 37 `possible-cross-campus-duplicate` are academic AUS/MY same-date rows with different intake labels. Normaliser: no pull request needed.

## 2026-10-21: snapshot 6204594

No rules changes (29 decisions, all applied, none unused; 1074 events, 75 flagged). `review_check.js` shows no PROBLEM lines and no new events, theme or campus changes. Worklist: 30 items, all the same rows as the earlier entries below; none has a provable partner, so each stays under "Needs a source" as listed in the third-run entry (row numbers 1-30 map to those lines; items 2, 5, 6, 7 were rechecked against listings and candidate partners are other campuses/rounds, not proven).
Official pages: **still not reachable**. monash.edu principal-dates returns HTTP 403 and web.archive.org closes the tunnel. Please allow monash.edu, monash.edu.my and web.archive.org.
The sync's window now ends 2027-10-21, but listings hold no 2027 scholarship, graduation, NOV12, Summer A or Allocate+ dates, so the `closing-may-be-after-window` rows still have no closing in the feed.
Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates"); remaining `possible-cross-campus-duplicate` (37) are academic AUS/MY same-date rows with different intake labels. Normaliser: no pull request needed.

## 2026-10-20 (manual, from the interactive session): graduation applications

Checked the 5 remaining one-day graduation-application rows against Wayback copies of the
official pages (the routine's environment can't reach monash.edu or web.archive.org). Their other
dates are not published:
- 2023 page (web.archive.org/web/20230727072932) and Oct 2025 page (web.archive.org/web/20251016142420)
  list only the September/October and December Australian rounds' openings and closings, never the
  October openings of the next April/May rounds.
- 2024 archive page (web.archive.org/web/20260325113921, .../archive/2024) lists the December round
  opening (1 Aug 2024) with no closing.
Recorded as 5 `unpair` decisions (an `unpair` now also clears the missing-partner flag) and 1
`separate` (2024-01-15 April-in-Malaysia vs May-in-Australia closings). Graduation applications are
now 15 periods plus these 5 single dates; a Gantt chart filtered on Is Period = 1 shows one bar per round.

## 2026-10-20 (third run): snapshot 006a368

9 decisions (23 total, all applied; no unused): 3 `pair`, 2 `merge`, 4 `separate`. Events 1080 -> 1074; flags 96 -> 82 (closing-without-opening 22 -> 17, opening-without-closing 21 -> 18, possible-cross-campus-duplicate 47 -> 39).
- `pair`: MY mid-semester break S1 2024 (04-01 to 04-05); AUS graduate research scholarships Round 1 (2025-09-01 to 2026-03-31) and Round 2 (2025-11-03 to 2026-05-31). The source labels these openings with the previous year (see the 1 Sep to 31 Mar and 1 Nov to 31 May rows already paired for 2024/2025).
- `merge`: MY Summer A (2026-01-30) and Summer B (2026-02-06) teaching ends into the AUS periods.
- `separate`: same-day different holidays 2023-04-08, 2026-03-20, 2026-03-23, 2026-06-01 (MY/ID, AUS/MY); their flags cleared.

Official pages: **not reachable**. monash.edu principal-dates returns HTTP 403 (Cloudflare challenge) and web.archive.org closes the tunnel, so nothing could be added from them. Please allow those domains (monash.edu, monash.edu.my, web.archive.org). `backfill/*.csv` and the .ics feeds hold no partners for the items below.

Needs a source (row: what is missing):
- AUS 2023-01-15 grad applications close May round: opening (2022). MY 2024-01-15 close April; AUS 2024-01-15 close May: openings (2023) not in any source. AUS/MY 2026-01-15 close April/May: opening (2025) not in snapshot.
- AUS 2024-08-01 grad applications open December round: closing absent.
- AUS 2025-12-08 grad ceremonies start December round: end absent. ID 2026-11-21 ceremonies start November round: end absent (MY 2026-11-29 is another campus's round, not proven).
- MY 2023-01-20, AUS 2023-01-27, AUS 2024-01-24 teaching ends (Oct/Nov intake 2022-23): openings pre-date the sources.
- AUS 2023-01-27 Allocate+ preference entry closes S1: opening absent (MY opens 2023-01-06 is another campus, different date).
- AUS 2023-03-31 and 2023-05-31 scholarship closes (Round 1/2, 2023): openings (2022) absent. AUS 2024-04-05 Round 3/2024 open: close (2024-08-31) absent. AUS 2026-09-01 Round 1/2026 open and 2026-11-01 Round 2/2026 open: closings (Mar/May 2027) beyond the window; 2026-11-01 is `closing-may-be-after-window`.
- Allocate+ adjustment opens: AUS 2024-09-16 Summer A, 2024-10-07 Summer B, 2025-09-15 NOV12, 2026-09-14 Summer B (SSB-02), 2026-10-05 Summer B: closings absent.
- AUS 2024-11-14 Orientation starts NOV12: end absent. AUS 2024-11-18, 2025-11-03, 2026-11-02, 2026-11-23 teaching starts (NOV12/Summer A): ends absent or beyond window. AUS 2024-12-23 mid-semester break starts NOV12: end absent.
- MY 2024-12-31 Re-enrolment (late) ends: the 2024-11-30 start already pairs with the 2024-12-13 end; the 12-31 end conflicts, so no pairing without a source.
- MY 2025-02-14 final assessments and teaching end Oct intake: start absent. AUS 2025-02-14, 2025-05-30, 2026-05-29 teaching ends (Summer A/SS-S1 variants), AUS 2026-07-27 teaching starts (S2-SS-02 variants), MY 2026-10-30 FY-32 ends, AUS 2026-11-27 MO-TP6 ends: partner with matching label not in the snapshot.
- Days forward of about 450 would be needed for the 4 `closing-may-be-after-window` rows.

Left: daylight saving `theme-other` (8; suggest a theme such as "Other dates" if the user wants them out of Other); academic AUS/MY same-date duplicates (different intake labels). Normaliser: no pull request needed.

## 2026-10-20 (second run): snapshot 006a368

No rules changes. Event changes since 2cd41a4 (1100 -> 1080) are only the effects of the 14 existing decisions, all applied (no unused decisions). `review_check.js` shows no PROBLEM lines, no new events and no theme or campus changes. Remaining flags (96 flagged) are the same set as the first review: daylight saving `theme-other` (8), unpaired openings/closings without a published partner, 4 `closing-may-be-after-window` (Days forward of about 450 would be needed), and same-day different holidays at MY/ID. Nothing new provable from the sources.

## 2026-10-20: snapshot 2cd41a4 (first full review)

14 decisions: 7 `pair` (Malaysia graduation ceremonies, 2023-2025: the source's "ceremonies end" row is the close of the period, labelled "start"), 7 `merge` (same public holiday at two campuses: 2023-01-02 AUS/MY New Year replacement; 2026 Chinese New Year, Hari Raya Aidilfitri days 1-2, Labour Day, Hari Raya Haji, Wesak at MY/ID). Events 1100 -> 1086.

Left as is:
- Daylight saving (8 `theme-other`): no suitable theme; suggest adding a theme (e.g. "Other dates"/"Calendar") if the user wants them out of Other.
- 2026-03-20/23 and 2026-06-01 MY/ID holidays and 2023-04-08: different holidays on the same day. `separate` cannot silence the flag because the rules never attempted to merge them, so the flag persists.
- Academic AUS/MY same-date duplicates (orientation, census, mid-semester break, assessment timetables): different intake labels, source wording; not merged.
- Unpaired openings/closings (teaching, Allocate+, scholarships, graduation applications): partners are not published or are labelled differently without proof; four 2026 openings (Summer A, NOV12, ID graduation) have `closing-may-be-after-window`; Days forward of about 450 would be needed to see their closings.
- Normaliser: no pull request needed this run.

## 2026-10-20: setup

No review yet. The first run reviews the whole snapshot.
