# Work item 136
Type: EFFICIENCY
Scope: FULL
Opened by: A1
Date: 2026-11-30
## What we want
scripts/recap_check.py (from 129):
(a) report_lines: the summary span starts at the first expected trading day (`exp[0]`), not `r['start']`; fixture with a weekend-dated earliest file.
(b) `_check` validates each `holidays` date with `date.fromisoformat`; a malformed date prints `RECAP: not checked (config/holidays.json unreadable (ValueError))`, not a pandas traceback (T16 leg).
(c) fixtures for the `(none due)` summary (one file dated today) and for the `TypeError` table leg (a non-string `covers` item).
## Evidence (for BUG/EFFICIENCY: log lines, files, test output)
logs/audit/2026-11-30-129.md (branch daily-fixes/2026-11-29) F-2, F-3, F-4: files {2026-11-21 (Sat), 2026-11-27} print `expected 4 (2026-11-21..2026-11-27)`. 07 point 4 / 06 P4 (traceback); 05 Deviations, 06 P1-P3 (defined lines with no test). Real data not affected today (earliest file 11-11 is a trading day).
## Root cause and prevention guardrail (BUG only)
n/a (EFFICIENCY).
## Recurring issue link (RI-#, if any)
RI-003 (no new occurrence).
## Done looks like
No Saturday or holiday in a summary span; malformed holiday date gives the named `not checked` line, exit 1; both defined lines pinned.
