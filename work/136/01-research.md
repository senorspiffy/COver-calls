# 01 Research brief - 136
## Question
Three follow-ups to item 129's `scripts/recap_check.py` (A1 audit logs/audit/2026-11-30-129.md F-2, F-3, F-4; 07 points 4 and 6):
(a) the summary span in `report_lines` should start at the first expected trading day (`exp[0]`), not at `r['start']` (the earliest file date, which can be a Saturday or a holiday);
(b) `_check` should check every `holidays` date with `date.fromisoformat`, so that a malformed date prints `RECAP: not checked (config/holidays.json unreadable (ValueError))` and exits 1 instead of ending in a pandas traceback;
(c) fixtures for the `(none due)` summary and for the `TypeError` table leg.
What do the code, the library docs and the NYSE calendar say, and what exact lines should the fixtures pin?

Prior work read: logs/recurring-issues.md (RI-003 lists this item as "Summary-span and fixture follow-ups -> 136"; RI-002, RI-008, RI-012, RI-015 and RI-016 also apply), logs/audit/2026-11-30-129.md, work/129/06-verification.md, work/129/07-audit-task.md. I searched logs/ and found no earlier work on 136.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Code as it is now (repo files, read 2026-11-30, branch daily-fixes/2026-11-30):
1. `report_lines` builds the span as `f"{r['start'].isoformat()}..{exp[-1].isoformat()}" if exp else "none due"` (scripts/recap_check.py L110). `r['start']` is `min(files)` (L77), so it is whatever the earliest file is named, trading day or not. [repo: scripts/recap_check.py L77, L110]
2. Candidates come from `expiries.business_days(start, et_now, table["holidays"])` (L84), which calls `pd.bdate_range(start, end, freq="C", holidays=list(holidays))` (ccbot/expiries.py L21). Candidates are sorted dates. `expected` keeps a candidate when `now >= due(d)`, and `due(d)` gets later as `d` gets later (05:30 New York on d+1, L65). So `expected` is a leading run of `candidates`, and `exp[0]` is the first trading day on or after `start`. [repo: scripts/recap_check.py L65, L84-85; ccbot/expiries.py L21]
3. A1 measured the defect: with files {2026-11-21 (Sat), 2026-11-27} and now 2026-11-30 15:00 UTC, the output was `expected 4 (2026-11-21..2026-11-27), present 1, absent 3`. The absent days were 11-23, 11-24 and 11-25, and 11-21 was listed as `RECAP EXTRA`. [repo: logs/audit/2026-11-30-129.md L75-77]
4. Today `_check` validates only `covers` (`[date.fromisoformat(x) for x in table["covers"]]`). For `holidays` it does only `list(table["holidays"])`, inside a `try` that catches `(OSError, ValueError, KeyError, TypeError)` and raises `NotChecked(f"config/holidays.json unreadable ({type(e).__name__})")`. [repo: scripts/recap_check.py L155-160]
5. `main` prints `RECAP: not checked (<reason>)` and returns 1 for any `NotChecked`. [repo: scripts/recap_check.py L188-192]
6. I3 probe P4: a holiday entry `"2026-13-01"` ended in a traceback, `ValueError: Month out of range in datetime string "2026-13-01"`, raised inside `recap_status` (pandas), not inside `_check`'s try. [repo: work/129/06-verification.md L138-142]
7. I3 probe P3: `covers [1, 2]` gave `RECAP: not checked (config/holidays.json unreadable (TypeError))`, exit 1. That is the defined TypeError leg, and no test pins it. [repo: work/129/06-verification.md L135-137; work/129/07-audit-task.md point 6]
8. I3 probe P1: a single file dated today, with now 2026-11-30T15:00:00+00:00, gave exit 0 and three lines: `RECAP: R @abc1234: expected 0 (none due), present 0, absent 0`, then `RECAP ABSENT: none`, then `RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, file present`. A1 got the same result on its own. [repo: work/129/06-verification.md L125-129; logs/audit/2026-11-30-129.md L73]
9. The existing tests replace the table by monkeypatching `rc.expiries.load_holidays` (test_holidays_unreadable_not_checked). `load_holidays` is `functools.cache`d, so a fixture has to monkeypatch it and must not write the real config file. [repo: tests/test_recap_check.py L339-347; ccbot/expiries.py L24-27]
10. The project declares `requires-python = ">=3.10"`. [repo: pyproject.toml L9]

Library docs:
11. `date.fromisoformat` returns a date "corresponding to a date_string given in any valid ISO 8601 format". Since 3.11 it accepts `'20191204'` and `'2021-W01-1'` as well as `'2019-12-04'`. "Changed in version 3.11: Previously, this method only supported the format YYYY-MM-DD." [https://docs.python.org/3/library/datetime.html]
12. The Python docs page does not name the exception `date.fromisoformat` raises for a malformed string (ValueError) or for a non-string (TypeError). Those exception types are UNVERIFIED in the docs. The TypeError leg is measured for `covers` items (finding 7). The ValueError leg has to be pinned by the new test. [https://docs.python.org/3/library/datetime.html]
13. pandas `bdate_range` `holidays`: "list-like or None ... Dates to exclude from the set of valid business days, passed to numpy.busdaycalendar, only used when custom frequency strings are passed." [https://pandas.pydata.org/docs/reference/api/pandas.bdate_range.html]
14. numpy `busdaycalendar` `holidays`: "array_like of datetime64[D] ... An array of dates to consider as invalid dates, no matter which weekday they fall upon ... NaT (not-a-time) dates are ignored." [https://numpy.org/doc/stable/reference/generated/numpy.busdaycalendar.html]
15. It is UNVERIFIED (no shell, not run) whether pandas accepts the 3.11+ ISO forms `"20261126"` or `"2026-W48-4"` as holiday strings, and whether it reads them as the same date that `fromisoformat` returns. Finding 14 says a NaT holiday is ignored, so if pandas turned a string into NaT, that holiday would drop out silently (an RI-002 shape). [https://numpy.org/doc/stable/reference/generated/numpy.busdaycalendar.html]

Calendar:
16. NYSE 2026 closures include Thanksgiving Day, Thursday, November 26. Friday, November 27 is an early close (1:00 p.m. ET), so it is a trading day. [https://www.nyse.com/markets/hours-calendars]
17. The NYSE page does not say outright that the exchange is closed on Saturdays and Sundays. "No Saturday in a summary span" rests on the repo rule (Mon-Fri, `business_days`) and is UNVERIFIED from the NYSE page itself. [https://www.nyse.com/markets/hours-calendars]

## Numbers used (show the math)
(a) Weekend-dated earliest file. Files {2026-11-21 Sat, 2026-11-27 Fri}, now 2026-11-30T15:00:00+00:00 (ET date 11-30, Mon):
- Candidates are the business days from 11-21 to 11-30 minus the holiday 11-26: 11-23, 11-24, 11-25, 11-27, 11-30. That is 5.
- Expected: d=11-27 is due 11-28 05:30 EST = 11-28 10:30 UTC, which is <= now. d=11-30 is due 12-01 10:30 UTC, which is > now, so 11-30 is not yet due. Expected = {11-23, 11-24, 11-25, 11-27}, 4 days, and 1 + 3 = 4 (present + absent).
- Line now: `expected 4 (2026-11-21..2026-11-27), present 1, absent 3` (finding 3).
- Line wanted: `expected 4 (2026-11-23..2026-11-27), present 1, absent 3` (exp[0] = 11-23).
- The run also prints `RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, no file yet` and `RECAP EXTRA: 2026-11-21 (Sat)`. Finding 3 quotes only the summary, absent days and EXTRA, so I2 should check this NOT YET DUE line by running the fixture.
- Holiday-dated earliest file (suggested second leg). Files {2026-11-26 Thu holiday, 2026-11-27}, now 2026-11-30T15:00Z. Candidates: 11-27, 11-30. Expected: {11-27}. Line wanted: `expected 1 (2026-11-27..2026-11-27), present 1, absent 0`, with `RECAP EXTRA: 2026-11-26 (Thu)`. Old code prints `(2026-11-26..2026-11-27)`. I worked this out by hand and did not run it (no shell).

(b) Malformed holiday. If `"2026-13-01"` replaces one `holidays` entry in a monkeypatched table, the expected output is exactly `RECAP: not checked (config/holidays.json unreadable (ValueError))` and exit 1 (L159-160, L190-192). This holds only if `date.fromisoformat("2026-13-01")` raises ValueError (finding 12: not in the docs, to be pinned by the test).

(c) (none due): file {2026-11-30}, now 2026-11-30T15:00:00+00:00. Candidates: {11-30}. Its due time is 12-01 10:30 UTC, which is > now. Expected: 0. The three P1 lines in finding 8 apply. TypeError leg: `covers: [1, 2]` gives `RECAP: not checked (config/holidays.json unreadable (TypeError))`, exit 1 (finding 7).

Due-time UTC values use EST (UTC-5) for late Nov/early Dec. This matches the 129 audit (`05:30 America/New_York on 2026-11-28 is 2026-11-28 10:30 UTC`, logs/audit/2026-11-30-129.md L42).

## Fit for a ~$3k account
- This is a check of the audit report only. It changes nothing in ccbot/, config/ or the trading path, and config/holidays.json is only read. Position size, assignment, dividends, taxes, commissions and liquidity are not affected.
- The value is fewer false "missed recap" lines reaching the person (RI-003), and a clean `not checked` line instead of a traceback (RI-002: never `none` and never a silent pass). Real data is not affected today: the earliest real file, 2026-11-11, is a trading day (request Evidence).

## Open questions
1. Python 3.10 vs 3.11+ (RI-008). A `fromisoformat` check passes `"20261126"` and `"2026-W48-4"` on 3.11+ but rejects them on 3.10 (finding 11). The string then goes to pandas unchanged (finding 15, UNVERIFIED). R3 has two ways to make the check strict and the same on every version. Option 1: require `date.fromisoformat(x).isoformat() == x`. Option 2: pass the parsed `date` objects to `business_days`, so the checked value is the value that is used. `business_days`'s docstring says "iterable of dates" (ccbot/expiries.py L18), but `bot.py` L166 and `expiries.py` L100 pass the raw strings today. Which option, and should the strict check also cover `covers`?
2. Should a non-list `holidays` (for example a single string, which `list()` would split into characters) be refused? Today `list(table["holidays"])` lets it through. Option 1 from question 1 would turn each character into a ValueError, but nothing tests that.
3. Mutants for I2 and I3 (RI-016 runner): put back `r['start']` in the span, which the (a) fixture should kill; remove the holiday validation, which the (b) leg should kill. A strict-format mutant is needed only if question 1 is adopted.
4. The NYSE page does not state weekend closure (finding 17). Should R2/R3 cite another primary source for it, or rely on the repo's Mon-Fri rule, as items 007 and 129 did?
