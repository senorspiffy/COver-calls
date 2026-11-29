# 01 Research brief - 129

## Question
A1's daily reports from 2026-11-24 to 2026-11-28 told the person that recaps for 2026-11-21 and 2026-11-26 "never ran". Which dates is a recap actually due for? How should A1 (or a read-only helper) work out the expected recap dates from the exchange calendar the project already keeps (config/holidays.json, RI-003), so that only missing NYSE trading days are reported?

Internal BUG item. Most sources are repo files (path + line). The exchange calendar facts come from NYSE and Nasdaq pages.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

Exchange calendar (primary sources)
- F1. NYSE lists Thanksgiving Day 2026 as "Thursday, November 26", a full-day holiday: "All NYSE markets observe U.S. holidays as listed below for 2026, 2027, and 2028." [https://www.nyse.com/markets/hours-calendars]
- F2. Friday 2026-11-27 is an early close, not a closure: "Each market will close early at 1:00 p.m. (1:15 p.m. for eligible options) on Friday, November 27, 2026". So 11-27 is a trading day and a recap is due for it. [https://www.nyse.com/markets/hours-calendars]
- F3. The NYSE page lists Core Trading Session hours ("9:30 a.m. to 4:00 p.m. ET") but does not say in words which weekdays it trades. It links to a "Trading Days" PDF, which I could not read. [https://www.nyse.com/markets/hours-calendars] [https://www.nyse.com/trade/trading-information]
- F4. The US weekday rule comes from Nasdaq, another US exchange: "Regular trading hours are from 9:30 AM to 4:00 PM Eastern Time (ET), Monday through Friday." and "the stock market is closed on weekends and observes specific holidays throughout the year." [https://www.nasdaq.com/articles/everything-you-need-know-about-stock-market-schedule] (The NYSE's own Mon-Fri wording is UNVERIFIED: the Trading Days PDF was not read.)
- F5. All 29 holidays in config/holidays.json L7-L12 and all 5 `early_closes` (L14) match the NYSE 2026-2028 table I read today: 2026-01-01 ... 2026-11-26, 2026-12-25; 2027 (Dec 24 observed); 2028 (no New Year's Day holiday because Jan 1 is a Saturday). Early closes: 2026-11-27, 2026-12-24, 2027-11-26, 2028-07-03, 2028-11-24. [https://www.nyse.com/markets/hours-calendars] [config/holidays.json L6-L14]
- F6. Veterans Day (2026-11-11) is not on the NYSE holiday list, so 11-11 is a trading day. This matches a recap existing for 11-11. [https://www.nyse.com/markets/hours-calendars] [request.md L11]

Weekdays (worked out from F1/F2: Thu 11-26 and Fri 11-27, stepping back 7 days at a time)
- F7. 2026-11-21 = Saturday, 2026-11-22 = Sunday, 2026-11-23 = Monday, 2026-11-28 = Saturday, 2026-11-29 = Sunday. [derived from https://www.nyse.com/markets/hours-calendars; request.md L10 `date -d 2026-11-21 +%a` -> Sat]

What the audit reports said
- F8. 2026-11-24.md L33: "No recap commit for 2026-11-21 (due Sat 11-22) ...". Two errors here. 11-21 is a Saturday and not a trading day (F7). 11-22 is a Sunday, not a Saturday (F7). The weekday was typed by hand and was wrong. [logs/audit/2026-11-24.md L33]
- F9. "Recap for 2026-11-21 ... absent" or "never ran" appears in 2026-11-25.md L31/L105, 2026-11-26.md L33/L109, 2026-11-27.md L33/L109 and 2026-11-28.md L33/L109. "Recap for 2026-11-26 ... never ran" appears in 2026-11-27.md L33/L109 and 2026-11-28.md L33/L109. Each of these lines also carries the 11-21 date forward. [logs/audit/2026-11-25.md .. 2026-11-28.md, Grep "Recap"]
- F10. 2026-11-28.md L33 also lists 11-27 as absent. That was correct: the recap was posted late, on 11-29. [logs/audit/2026-11-28.md L33; logs/audit/2026-11-29.md L38]
- F11. 2026-11-29.md L38-L39 corrects the earlier reports. Recaps on the branch: 11-11, 11-12, 11-13, 11-16 to 11-20, 11-23, 11-24, 11-25, 11-27, which is "every NYSE trading day from 11-11 to 11-27". [logs/audit/2026-11-29.md L38-L39]

Rules in the repo
- F12. Job B of .claude/agents/a1-auditor.md (L14-L26) has no sentence about the recap branch or recap due dates. Grep for "recap" in .claude/, templates/ and scripts/ returns nothing. Nothing written down tells A1 how to compute a due date. [.claude/agents/a1-auditor.md L14-L26; Grep `[Rr]ecap` over .claude/**, templates/**, scripts/** = no matches]
- F13. journal/RECAP_INSTRUCTIONS.md is not on this branch (Glob finds no file). It lives only on origin/claude/project-thread-f64g3k. I have no shell, so I could not read it there. The quotes "covers the previous trading day" and "step 5: holiday = one line and stop" come from request.md L7 and were not checked by me: UNVERIFIED. [request.md L7; Glob `**/RECAP_INSTRUCTIONS.md` on daily-fixes/2026-11-29 = none]

Code that can be reused
- F14. `ccbot/expiries.business_days(start, end, holidays)` already returns Mon-Fri dates with the holidays removed (pandas `bdate_range(freq="C", holidays=...)`). `load_holidays()` reads config/holidays.json once. [ccbot/expiries.py L17-L27]
- F15. `scan_calendar(today, days=120)` uses the fixed window today-35 .. today+120 and raises when that window leaves `covers`. A recap check only looks back, so reusing scan_calendar as it is would make the recap check refuse from 2028-09-03 (RI-003 follow-up 2), about 4 months earlier than needed. [ccbot/expiries.py L91-L100; logs/recurring-issues.md RI-003 L55]
- F16. `ccbot/tickers._next_trading_day` already uses the same rule, "weekday < 5 and date not in holidays", reading only `holidays`, not `early_closes`. [ccbot/tickers.py L72-L78]

## Numbers used (show the math)
- Expected recap dates, 2026-11-11 .. 2026-11-27, with Mon-Fri minus config/holidays.json:
  - Calendar days from 11-11 to 11-27 inclusive: 27 - 11 + 1 = 17.
  - Weekend days: 11-14, 11-15, 11-21, 11-22 = 4 (F7; 11-14/15 are 7 days before 11-21/22).
  - Holidays: 11-26 = 1 (F1). 11-11 is not a holiday (F6). 11-27 is an early close, still a trading day (F2).
  - 17 - 4 - 1 = 12 expected: 11-11, 12, 13, 16, 17, 18, 19, 20, 23, 24, 25, 27.
- Recaps on the branch (request.md L11, 2026-11-29.md L38): 3 (11-11..13) + 5 (11-16..20) + 3 (11-23..25) + 1 (11-27) = 12. Same set, 0 missing.
- Wrong "absent" lines for the person: 11-21 in 5 reports (11-24 to 11-28) and 11-26 in 2 reports (11-27, 11-28) = 7 report-days, i.e. 5 days running with at least one false item (request.md L9, L12).
- Proposed fixture (request.md L15), as checks:
  - today = 2026-11-29 (Sun) -> previous trading day = 2026-11-27 (Fri: 11-28 Sat, 11-27 trades, F2).
  - 2026-11-21 not in expected (Sat). 2026-11-26 not in expected (holiday). 2026-11-27 in expected (early close counts as trading).
  - Count from 11-11 to 11-27 = 12 (above), so a calendar-day mutation (17) or a "Mon-Fri, no holidays" mutation (13) fails the test.

## Fit for a ~$3k account
No trading effect. The recap is a journal file (journal/recaps/), so no order, price, premium, assignment, dividend or tax figure changes. The cost is the person's time: 5 days of asking them to check a VPS/Claude-app run that was never due. The fix is a sentence in a1-auditor.md job B, plus an optional read-only helper with no broker or data access. It does not touch ccbot's trading path.

## Proposal for R2/R3 (from request.md L15, refined by F8, F12-F16)
1. Sentence for a1-auditor.md job B, wording adjusted: "Recap branch: expected dates = NYSE trading days (Mon-Fri, not in config/holidays.json `holidays`; an `early_closes` date is a trading day) from <start> up to the previous trading day; list a recap as absent only for such a day, with its weekday from code or `date`, never typed by hand." The weekday clause comes from F8.
2. Optional helper, read-only. For example, `expected_recap_dates(start, today)` in ccbot/expiries.py, reusing `business_days(start, prev_trading_day, load_holidays()["holidays"])`. It raises when start or today falls outside `covers`, the same loud refusal as scan_calendar, but over the backward window only (F15). A `scripts/check_pipeline.py --recaps <branch>` mode would list `journal/recaps/*.md` on that branch and print `RECAP ABSENT: <date> (<Ddd>)` / `RECAP ABSENT: none`.
3. Test (fixture above): 11-21 and 11-26 not expected, 11-27 expected, 12 dates from 11-11 to 11-27. A mutation that drops holidays or uses calendar days fails. A mutation that adds `early_closes` to the closed set fails on 11-27.

## Open questions
- Q1. The schedule of the recap run is not in this repo (F13). Which morning(s) run, and at what UTC time? 2026-11-27.md L33 says "due 2026-11-27 10:30 UTC" for the 11-26 recap, and 2026-11-29.md L38 calls the 11-27 recap "the Saturday run". This decides whether the newest trading day counts as "not yet due" when A1 runs before that time. UNVERIFIED until someone reads journal/RECAP_INSTRUCTIONS.md on origin/claude/project-thread-f64g3k.
- Q2. Holiday step 5 ("holiday = one line and stop", request.md L7, UNVERIFIED): does a run on the morning after a holiday write a one-line file named after the holiday date? If it does, A1 should ignore such a file rather than count it. On the branch no `2026-11-26.md` exists, and 2026-11-27.md L3 says "11-26 skipped (holiday)" (request.md L11).
- Q3. Start date for the expected range. Options: the first recap on the branch (11-11), the previous daily report's last confirmed date, or a fixed N trading days back. This is R3's choice. The first option needs no stored marker.
- Q4. The NYSE "Trading Days" PDF (linked from https://www.nyse.com/trade/trading-information) was not read. If it states the weekday rule, cite it in place of the Nasdaq page (F4).
