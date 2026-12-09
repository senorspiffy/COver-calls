# 01 Research brief - 145
## Question
Follow-up to item 136 (A1 PASS, logs/audit/2026-12-01-136.md "Follow-ups" 1 and 2; work/136/06-verification.md "Sent back" follow-up 1). For `scripts/recap_check.py` and `tests/test_recap_check.py`:
(a) Which fixtures through `main` would make the surviving mutants I3-d (parse `holidays[1:]`), I3-e (parse `holidays[:-1]`) and A1 a5 (pass only November holidays) fail? This includes the year-end span 2026-12-21..2027-01-04 that A1 asked for, plus legs that corrupt the first and the last `holidays` entry.
(b) What does `_check` do today with `"holidays": []`, `"holidays": {}`, an unvalidated `early_closes`, and `covers` with lo > hi? What would a named refusal need?
(c) Do the NYSE facts behind config/holidays.json still match the primary source?

Prior work read: logs/recurring-issues.md (RI-003 L58 names this item as "Year-end fixture and first/last corruption legs -> 145". RI-002 L33 lists "136 holidays []/{} and covers lo>hi accepted -> 145" as a near miss that was not counted. RI-001, RI-015 and RI-016 also apply), work/136/request.md, 01, 03, 06, 07, logs/audit/2026-12-01-136.md, logs/audit/2026-11-30.md L128, scripts/recap_check.py, ccbot/expiries.py, config/holidays.json, tests/test_recap_check.py, tests/test_calendar.py. Nothing in logs/ after 2026-12-01 adds technical findings on 145. The later entries are scheduling only: STUCK/parked, then "run 2026-12-09" (logs/audit/2026-12-09.md L21).

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
NYSE calendar (primary source, fetched 2026-12-09; WebFetch returned a stored copy dated 2026-12-09):
1. The NYSE page lists 2026 closures: Jan 1 (Thu), Jan 19, Feb 16, Apr 3, May 25, Jun 19, Jul 3 (observed), Sep 7, Nov 26 (Thu), Dec 25 (Fri). That is 10 dates. [https://www.nyse.com/markets/hours-calendars]
2. The NYSE page lists 2027 closures: Jan 1 (Fri), Jan 18, Feb 15, Mar 26, May 31, Jun 18 (observed), Jul 5 (observed), Sep 6, Nov 25, Dec 24 (observed, "because Christmas falls on a Saturday"). That is 10 dates. [https://www.nyse.com/markets/hours-calendars]
3. The NYSE page lists 2028 closures: Jan 17, Feb 21, Apr 14, May 29, Jun 19, Jul 4, Sep 4, Nov 23, Dec 25 (Mon). That is 9 dates. Its footnote says "Jan 1, 2028 falls on a Saturday, so no holiday is observed". [https://www.nyse.com/markets/hours-calendars]
4. The NYSE page lists these early closes (1:00 p.m.): Fri Nov 27 2026, Thu Dec 24 2026, Fri Nov 26 2027, Mon Jul 3 2028, Fri Nov 24 2028. That is 5 dates. [https://www.nyse.com/markets/hours-calendars]
5. config/holidays.json L6-L14 holds exactly the 29 dates in findings 1-3 and the 5 early closes in finding 4. I compared them one by one, and none is missing or extra. `covers` is `["2026-01-01", "2028-12-31"]` (L5). [repo: config/holidays.json L5-L14; https://www.nyse.com/markets/hours-calendars]
6. So the first `holidays` entry is 2026-01-01 and the last is 2028-12-25. The first entry equals `covers` lo. [repo: config/holidays.json L5, L7, L12]
7. The NYSE page does not state that the exchange is closed on weekends. Item 136 sourced that from Nasdaq (R3 row 17, VERIFIED). [repo: work/136/03-handoff.md L54; https://www.nasdaq.com/articles/everything-you-need-know-about-stock-market-schedule]. I did not re-fetch the Nasdaq page.

Code as it is now (repo files, read 2026-12-09, branch daily-fixes/2026-12-09):
8. Inside one try, `_check` does four things in order: `table = expiries.load_holidays()`, a two-item unpack of the parsed `covers`, `if not isinstance(table["holidays"], list): raise TypeError(...)`, and `hol = [date.fromisoformat(x) for x in table["holidays"]]`. Any of `(OSError, ValueError, KeyError, TypeError)` becomes `RECAP: not checked (config/holidays.json unreadable (<Name>))`. [repo: scripts/recap_check.py L158-L165]
9. `main` prints `RECAP: not checked (<reason>)` and returns 1 for every `NotChecked`. [repo: scripts/recap_check.py L193-L197]
10. `"holidays": []` passes the list check and parses to `hol = []`. The run then goes ahead with zero holidays: `business_days` gets an empty list (L85, ccbot/expiries.py L21). In 136, R3 derived the same outcome for `""` (TWELVE at 11-29 12:00Z gives 2026-11-26 ABSENT, exit 0) before the list check existed. [repo: scripts/recap_check.py L161-L163, L85; ccbot/expiries.py L21; work/136/03-handoff.md L137]
11. Correction to the request text "{} ... not refused": a JSON object is decoded as a Python `dict` [https://docs.python.org/3/library/json.html], and `isinstance(<dict>, list)` is False, so `"holidays": {}` (or any object) already raises TypeError at L161-L162 and gives `unreadable (TypeError)`, exit 1. What is missing is a test: A1's mutant a6 (`isinstance(..., (list, dict))`) SURVIVED because no leg uses a dict. [repo: scripts/recap_check.py L161-L162; logs/audit/2026-12-01-136.md L84, L147]. I derived this by hand and did not run it (no shell).
12. A whole table that is `{}` raises KeyError on `table["covers"]`, and a whole table that is `[]` raises TypeError on `[]["covers"]`. Both are refused today, but no leg pins either. [repo: scripts/recap_check.py L160]. The `[]` subscript exception type is UNVERIFIED (not run).
13. Correction to "covers lo>hi not refused": `recap_status` raises NotChecked when `start < lo or et_now > hi` (L82-L84), and L79 has already ensured `start <= et_now`. So a run passes only if lo <= start <= et_now <= hi, which forces lo <= hi. With lo > hi, every run therefore ends in `RECAP: not checked (holiday table covers <lo>..<hi>; add NYSE dates for <year>)`, exit 1. The refusal is fail-closed but has the wrong reason: it asks for more NYSE dates instead of naming a bad table. No test pins it. [repo: scripts/recap_check.py L79-L84]. I derived this by hand and did not run it.
14. `covers` as a JSON object with exactly two date keys (e.g. `{"2026-01-01": 0, "2028-12-31": 0}`) would be unpacked from its keys and accepted, both in `_check` L160 and in `recap_status` L81. This is a dict-shape residual next to finding 11. UNVERIFIED (it rests on dict iteration yielding keys; the stdtypes page fetch did not reach the dict section, and I did not run it).
15. `early_closes` is never read by `scripts/recap_check.py`: `_check` and `recap_status` do not touch it. The module docstring says only that "an `early_closes` day is a trading day" (L8-L9), and the code gives that result by not excluding the day. [repo: scripts/recap_check.py L8-L9, L69-L95, L151-L172]
16. The only code reader of `early_closes` is the bot's banner, `date.isoformat() in expiries.load_holidays()["early_closes"]`. That is a raw-string membership test, so a malformed or non-string entry would silently never match. [repo: ccbot/bot.py L271]
17. `tests/test_calendar.py::test_holiday_table_matches_nyse` already pins the real file: 29 holidays equal to a hard-coded set, early closes equal to a 5-date set, `not early & hol`, and `covers == ["2026-01-01", "2028-12-31"]`. This guards the shipped file, not the runtime refusal in recap_check. [repo: tests/test_calendar.py L65-L85]
18. `load_holidays` is `functools.cache`d, so any validation must not assign into the returned dict. 136 pinned this with `test_holidays_cache_not_altered`. [repo: ccbot/expiries.py L24-L27; tests/test_recap_check.py L454-L463]
19. Every fixture through `main` today is dated 2026-11, 2027-03 (`test_dst_due_0930_utc`) or 2028-12-28..2029-01-01 (`test_covers_edges_and_tz`). Of the 29 holidays, only 2026-11-26 falls inside any run's candidate window, which is why I3-d, I3-e and a5 survive. [repo: tests/test_recap_check.py L83-L266; logs/audit/2026-12-01-136.md L141-L143]
20. The 10 `BAD_LEGS` corrupt only the interior entry 2026-11-26 (`hol.index("2026-11-26")`) or whole keys. No leg touches `holidays[0]` or `holidays[-1]`, and none touches `early_closes`. [repo: tests/test_recap_check.py L410-L441]
21. Mutant results at 136: I3-d and I3-e SURVIVED (0 of 44 ids failed), a5 SURVIVED, and a6 SURVIVED. [repo: work/136/06-verification.md L246-L249, L278-L279; logs/audit/2026-12-01-136.md L126-L128]

Library docs:
22. JSON-to-Python decoding: object to dict, array to list, string to str, null to None. [https://docs.python.org/3/library/json.html]
23. `date.fromisoformat` accepts YYYY-MM-DD and, from 3.11, more ISO forms. 136 sourced its exception types from the CPython sources: TypeError for a non-str, ValueError for a malformed str. [repo: work/136/03-handoff.md L48-L49 rows 11-12; https://docs.python.org/3/library/datetime.html]. I did not re-fetch these on 2026-12-09. A1 measured `'2026-13-01'` -> ValueError and `20261126` -> TypeError (logs/audit/2026-12-01-136.md L36).

## Numbers used (show the math)
Weekday anchors: 2026-11-30 is a Monday (tests/test_recap_check.py L367), so the Mondays in Dec 2026 are 7, 14, 21 and 28. NYSE gives Dec 25 2026 as Fri, Jan 1 2027 as Fri and Dec 25 2028 as Mon (findings 1-3). Due time: 05:30 America/New_York on D+1, which in EST is 10:30 UTC (scripts/recap_check.py L64-L66; 136 row 25). All fixture dates below are in EST, and US DST 2027 starts in March (test L150-L156). Every output line here is hand-derived from the code and has not been run (no shell). I2 measures them.

(A) Year-end 2026 fixture, as A1 asked. Files on every trading day 2026-12-21..2027-01-04, now 2027-01-05T12:00:00+00:00 (ET 07:00, ET date 01-05):
- Weekdays from 12-21 to 01-05: 21, 22, 23, 24, 25, 28, 29, 30, 31, 01-01, 01-04, 01-05, which is 12. Removing the holidays 12-25 and 01-01 leaves 10 candidates. 12-24 is an early close, so it remains a trading day.
- 01-04 is due 01-05 10:30Z, which is <= 12:00Z, so it is expected. 01-05 is due 01-06 10:30Z, which is > now, so it is not yet due.
- Expected = 9 (21, 22, 23, 24, 28, 29, 30, 31, 01-04). Present = 9 and absent = 0, and 9 = 9 + 0.
- Whole output, 3 lines: `RECAP: <REF> @abc1234: expected 9 (2026-12-21..2027-01-04), present 9, absent 0` / `RECAP ABSENT: none` / `RECAP NOT YET DUE: 2027-01-05 (Tue), due 2027-01-06 10:30 UTC, no file yet`.
- Cross-check: Dec 2026 has 23 weekdays (4 + 5 + 5 + 5 + 4) minus 12-25, which is 22. That matches `test_trading_day_counts_match_nyse_pdf` (2026, 12): 22 (tests L324).
- Under a5 (November holidays only), 12-25 and 01-01 become expected with no file. That gives 2 ABSENT lines and `expected 11`, so the fixture kills a5.
- Under I3-d and I3-e, the dropped entries are 2026-01-01 and 2028-12-25, and both lie outside this window. **So the year-end fixture alone does not kill I3-d or I3-e.**

(B) First-holiday fixture (entry 2026-01-01 = covers lo). Files {2026-01-01 Thu, 2026-01-02 Fri}, now 2026-01-05T12:00:00+00:00:
- start = 01-01, which is >= lo, so it is allowed (L82).
- The weekdays 01-01, 01-02 and 01-05, minus holiday 01-01, leave candidates [01-02, 01-05]. 01-02 is due 01-03 10:30Z and is expected. 01-05 is not yet due.
- Whole output, 4 lines: `expected 1 (2026-01-02..2026-01-02), present 1, absent 0` / `RECAP ABSENT: none` / `RECAP NOT YET DUE: 2026-01-05 (Mon), due 2026-01-06 10:30 UTC, no file yet` / `RECAP EXTRA: 2026-01-01 (Thu)`.
- Under I3-d (or a5), 01-01 becomes a candidate and is present: `expected 2 (2026-01-01..2026-01-02), present 2`, with no EXTRA line. The fixture kills both.

(C) Last-holiday fixture (entry 2028-12-25 Mon). Files {2028-12-22 Fri, 2028-12-26 Tue}, now 2028-12-27T12:00:00+00:00:
- Candidates are 22, 26 and 27. 22 is due 12-23 10:30Z and is expected. 26 is due 12-27 10:30Z, which is <= 12:00Z, so it is expected. 27 is not yet due.
- Whole output, 3 lines: `expected 2 (2028-12-22..2028-12-26), present 2, absent 0` / `RECAP ABSENT: none` / `RECAP NOT YET DUE: 2028-12-27 (Wed), due 2028-12-28 10:30 UTC, no file yet`.
- Under I3-e (or a5), 12-25 becomes expected with no file, which gives `RECAP ABSENT: 2028-12-25 (Mon), due 2028-12-26 10:30 UTC`. The fixture kills both.
- The covers check passes because et_now 12-27 <= hi 12-31.

(D) Corruption legs (`BAD_LEGS` style, TWELVE, now 2026-11-29T12:00Z): `holiday-first-month-13` sets `hol[0] = "2026-13-01"` and `holiday-last-month-13` sets `hol[-1] = "2028-13-25"`. Each gives `unreadable (ValueError)`, exit 1. Under I3-d the first entry is never parsed, so the run continues and exits 0 with 12 present, and the first leg kills it. Under I3-e the same happens with the last leg.

(E) Optional year-end 2027 fixture: 2027-12-24 is a Friday holiday, 2027-12-31 is a trading Friday, and 2028-01-01 is a Saturday with no holiday observed (finding 3). Weekdays 2027-12-20..2028-01-03 number 11 (20-24, 27-31, 01-03). Minus 12-24, that leaves 10 trading days. This pins the "Saturday holiday not observed" case. No current mutant needs it.

(F) Feasibility of new refusals on the real table (RI-001: computed, not assumed):
- `holidays` non-empty: 29 > 0.
- Per covered year: 2026 has 10, 2027 has 10 and 2028 has 9, so every year has at least 1 (findings 1-3).
- covers lo 2026-01-01 < hi 2028-12-31.
- 29 of 29 holidays lie within covers.
- `early_closes`: 5 of 5 are strings that parse, 0 of 5 overlap holidays (test_calendar L84), and 5 of 5 are weekdays (Fri, Thu, Fri, Mon, Fri, per finding 4).
- So each proposed check passes the shipped file, and the real output should be unchanged.

## Fit for a ~$3k account
- This changes the audit-report checker and its tests only. There is no order, broker, capital or ticker-screen path. Position size, assignment and early-exercise risk, dividends, taxes, commissions and liquidity are not affected. Paper trading only.
- The value is that the person sees no false or misleading "missed recap" lines (RI-003). A bad holiday table gives a named `not checked` line instead of a run with zero holidays (RI-002). The year-end window is live soon: the 2026-12-25 and 2027-01-01 closures fall in the next 4 weeks, and these are the first holidays after 11-26 that the daily recap check will meet.
- Ticker screen (step 3a): not applicable. No ticker is screened and no `MISSING_POLICY` input is read.

## Open questions
1. Which exception name should each new refusal use? Options: `holidays == []` -> `ValueError("holidays is empty")`; lo > hi -> `ValueError("covers lo > hi")`. Both would print `unreadable (ValueError)` under the current except tuple and message (L164-L165). Or does the request's "named error" mean new reason text? 136's R2 AGAINST 3 kept the `unreadable` wording because the request fixed it (work/136/03 row 50).
2. Should the empty check be "non-empty" or "at least one holiday in each covered year"? The per-year form also catches a table whose 2027 block was dropped, while `[]` is caught by both. The real table gives 10/10/9 (Numbers F).
3. How deep should `early_closes` validation go? Options: list type; each entry `fromisoformat`; disjoint from `holidays`; weekday; inside covers. recap_check does not use the value (finding 15), so validating it there only fails closed on table damage. The live reader is bot.py L271 (finding 16). Should the same check be shared with bot.py, or is that out of scope? (136 kept `scan_calendar` out of scope.)
4. Should `covers` also be type-checked as a list (finding 14, dict with 2 keys is accepted)? And should the holidays be checked to lie inside covers?
5. Should finding 13 (lo > hi already fails closed, with a misleading reason) be reworded to a named reason, or only pinned by a test? The request asks for a named error.
6. Should the whole-table legs `{}` and `[]` (finding 12) and `"holidays": {}` (finding 11, kills a6) be added to `BAD_LEGS`?
7. Mutants for I2/I3 (RI-016 runner, RI-015 env): I3-d, I3-e, a5 and a6 from 136 should now be KILLED by (A)-(D) and a dict leg. New rows would be: the empty check removed, the lo > hi check removed, and each early_closes check removed.
