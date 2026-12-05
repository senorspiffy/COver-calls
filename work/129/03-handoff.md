# 03 Research hand-off - 129
Status: READY
Scope note: FULL (request.md), BUG. Five files change, all through I1-I3. New: `scripts/recap_check.py`, `tests/test_recap_check.py`. Edited: `.claude/agents/a1-auditor.md` job B (one bullet), `templates/daily-audit.md` (one section), `scripts/probe_guardrails.py` (one PROBES entry). `.claude/` and `templates/` are RULE_PATHS, so `RULES BRANCH:` will name the branch and the person approves the new text in PR review. Nothing in ccbot/, config/ or the trading path changes; config/holidays.json is read only. R3 has no shell: every count below is computed by hand from the cited sources, and the branch listing in step 1 is a **prediction** taken from A1's evidence (request.md L11, logs/audit/2026-11-29.md L38), which I2 measures before any edit. Line numbers are from my read of branch daily-fixes/2026-11-29 on 2026-11-29.

Facts supplied by the orchestrator and used here: (a) the person's time zone is US Eastern (the person, 2026-11-12, project memory, relayed by the orchestrator; R3 cannot open project memory, so this is a relayed statement by the person, not a web source); (b) the recap runs Tue-Sat 5:30 AM ET; (c) a copy of `origin/claude/project-thread-f64g3k:journal/RECAP_INSTRUCTIONS.md` (unchanged), which I read: L3 "Runs Tue-Sat at 5:30 AM (user's local time) and covers the previous trading day (Mon-Fri runs of the paper bot)."; L25 "5. If the VPS can't be reached or no run happened (holiday, error), say so in one line and stop." Cross-check of (a): late Nov 2026 is EST (UTC-5). US DST ended Sunday 2026-11-01 (the first Sunday of November; time.now's 2026 page lists "01 Nov 2026 - Daylight Saving Time Ends"). So 05:30 ET = 10:30 UTC, which matches the audits' "due 2026-11-27 10:30 UTC" (logs/audit/2026-11-27.md L33) and "due 2026-11-21 10:30 UTC" (logs/audit/2026-11-20-083.md L18). Observation, not a conflict: on-time recaps were committed at 10:11 and 10:12 UTC (2026-11-25.md L31, 2026-11-26.md L33), a few minutes before 10:30 UTC. A recap that arrives before its due time is simply present. The rule below only decides when a missing recap counts as absent.

"Done looks like" restated: the daily report's recap line comes from a script that A1 runs and pastes. The script lists as absent only NYSE trading days whose recap was due (05:30 America/New_York the next day) and has no `journal/recaps/<date>.md`. Fixtures show Saturday 2026-11-21 and holiday 2026-11-26 are never listed, early close 2026-11-27 is, a recap not yet due is not listed as absent, and a failed or empty branch read prints `not checked`, never `none`.

Chosen design (R1 P1-P3, R2 FOR 1-3 and AGAINST 2-3, with changes): (1) a pure, tested due-date rule in a new `scripts/recap_check.py`. It reads config/holidays.json through `ccbot.expiries.load_holidays` / `business_days` and changes nothing in ccbot. It does its own `git ls-tree`, and any failure prints `not checked`. (2) Due time = 05:30 America/New_York on the day after the trading day (zoneinfo, so DST is handled; no fixed UTC offset). (3) Start = the earliest recap file on the branch (R1 Q3 option 1, no stored marker). (4) The a1 sentence, a template section and a probe entry, so the rule is not prose-only (RI-010). Not adopted: R1's `check_pipeline.py --recaps` mode (rows 26, 49), R1's date-only "up to the previous trading day" (row 25), R2's "explained" relabel (row 47).

Recurring issues checked (item 013). Open and ESCALATED entries:
- RI-001 (ESCALATED). Every window rule in step 2 has a computed count in the Feasibility column: trading days 753 of 1,096 calendar days in `covers` 2026-01-01..2028-12-31, equal to NYSE's own Trading_Days.pdf totals (251/251/251); 12 of 17 for 2026-11-11..11-27; due-time mapping 5 of 5 weekdays to a Tue-Sat run. The empty cases (0 recap files, a window outside `covers`) have named `not checked` results, not an assumed candidate.
- RI-014 (OPEN). `git ls-tree <ref>` reads only the tip tree of the ref, not history, so a shallow clone does not change the result. A single-branch clone has no `origin/claude/...` ref, so ls-tree fails → `RECAP: not checked (...)`, exit 1 (step 3 fixture T9).
- RI-016 (OPEN). 124's shared runner is not merged. I2/I3 mutant rows (step 7) must still show an unmutated BASE row with exit 0 that collects the same test ids as each mutant row, and that the files equal the build commit (05/06 note).
- GUARDED entries also checked:
  - RI-002: a missing input is never filled. Git failure, an empty listing, a date outside `covers` and a missing tz database each print `RECAP: not checked (<reason>)`, exit 1, and never `RECAP ABSENT: none` (Missing inputs; T8-T11).
  - RI-003: this item (occurrence 2). The rule uses config/holidays.json, not calendar days or bare Mon-Fri. The probe entry (step 6) re-checks it daily.
  - RI-004/005: each worked example in Self-check is run against the rule's own trigger (`now >= due`), with the boundary 10:29:59 vs 10:30:00 UTC.
  - RI-006: no hand count is pasted by A1. The script prints the expected/present/absent counts. The fact-check totals are left to check_handoff.
  - RI-007: Scope FULL. Code goes through I1-I3.
  - RI-008: `zoneinfo` is stdlib from 3.9 (pyproject ≥ 3.10). No same-quote nested f-strings. I2 runs `python3.11 -m py_compile` where available.
  - RI-009: the branch read is in the script, with an explicit not-checked path. A1's existing fetch-refspec check (a1-auditor.md L22) still applies.
  - RI-010: the duty has a template section, a text pin and a daily probe, not only agent text.
  - RI-012: file names are classified with a fullmatch on `\d{4}-\d{2}-\d{2}\.md` plus `date.fromisoformat`, never a substring search.
  - RI-015: every mutant/probe run sets `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX`, and the env-check line is pasted (item 107).
- Not applicable: RI-011 (no branch diff), RI-013 (no realtest change).

Prevention guardrail (r3 duty 3, BUG). The request proposed one a1 sentence plus an optional helper and test. The map has more than that: a tested script (step 2-3), the sentence (step 4), a template section where the output must be pasted (step 5), and a daily probe that fails if the holidays argument is dropped (step 6).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 1. request / 01 Q: A1 reports 11-24 to 11-28 told the person recaps for 11-21 and 11-26 "never ran"/"absent" | logs/audit/2026-11-24.md L33, 11-25 L31/L105, 11-26 L33/L109, 11-27 L33/L109, 11-28 L33/L109 (Grep) | VERIFIED | |
| 2. F1: Thanksgiving 2026 "Thursday, November 26"; "All NYSE markets observe U.S. holidays as listed below for 2026, 2027, and 2028." | https://www.nyse.com/markets/hours-calendars | VERIFIED | |
| 3. F2: "Each market will close early at 1:00 p.m. (1:15 p.m. for eligible options) on Friday, November 27, 2026"; trading day | https://www.nyse.com/markets/hours-calendars | VERIFIED | |
| 4. F3: NYSE page gives Core 9:30-4:00 ET, no weekday words, links a Trading Days PDF that R1 could not read | https://www.nyse.com/markets/hours-calendars; https://www.nyse.com/trade/trading-information | VERIFIED in part; fixed | R3 read the PDF (https://www.nyse.com/publicdocs/Trading_Days.pdf, linked as "Trading days for 2026, 2027, and 2028"). It gives estimated counts, not weekday names. US Cash Equities: 2026 total 251, Nov 2026 20, Dec 2026 22; 2027 total 251, Nov 21, Dec 22; 2028 total 251, Nov 21, Dec 20. All match Mon-Fri minus holidays.json (Self-check 2-3). |
| 5. F4: Nasdaq "Regular trading hours are from 9:30 AM to 4:00 PM Eastern Time (ET), Monday through Friday." and "the stock market is closed on weekends and observes specific holidays throughout the year" | https://www.nasdaq.com/articles/everything-you-need-know-about-stock-market-schedule | VERIFIED | |
| 6. F4 parenthetical: NYSE's own Mon-Fri rule UNVERIFIED | https://www.nyse.com/publicdocs/Trading_Days.pdf | fixed | The PDF has no Mon-Fri sentence, but its 3 yearly and 6 Nov/Dec counts equal Mon-Fri minus the NYSE holiday table exactly (Self-check 2-3). The rule is corroborated by NYSE's own counts plus Nasdaq's wording. |
| 7. F5: all 29 holidays and 5 early closes in config/holidays.json L6-L14 match the NYSE 2026-2028 table | config/holidays.json L6-L14; https://www.nyse.com/markets/hours-calendars | VERIFIED | R3 compared each date: 2026 10, 2027 10 (12-24 observed), 2028 9 (no Jan 1); early closes 2026-11-27, 2026-12-24, 2027-11-26, 2028-07-03, 2028-11-24 |
| 8. F6: Veterans Day not on the NYSE list, so 11-11 trades | https://www.nyse.com/markets/hours-calendars | VERIFIED | |
| 9. F7: 11-21 Sat, 11-22 Sun, 11-23 Mon, 11-28 Sat, 11-29 Sun | NYSE table ("Thursday, January 1" 2026; "Thursday, November 26"); computed | VERIFIED | Self-check 12 |
| 10. F8: 2026-11-24.md L33 "No recap commit for 2026-11-21 (due Sat 11-22)"; 11-21 is not a trading day; 11-22 is a Sunday | logs/audit/2026-11-24.md L33 | VERIFIED | |
| 11. F9: 11-21 absent in 11-25 L31/L105, 11-26 L33/L109, 11-27 L33/L109, 11-28 L33/L109; 11-26 in 11-27 and 11-28 L33/L109 | logs/audit/2026-11-25.md .. 2026-11-28.md | VERIFIED | Note: 2026-11-24.md L49/L72 also asked the person about a recap "missing for 11-22" (a Sunday, no run scheduled) |
| 12. F10: 11-28 L33 listing 11-27 as absent was correct; recap posted 11-29 | logs/audit/2026-11-28.md L33; 2026-11-29.md L38 (40babdc, 2026-11-29 20:27 UTC) | VERIFIED | |
| 13. F11: 11-29 L38-L39 correction; recaps 11-11..13, 11-16..20, 11-23..25, 11-27 | logs/audit/2026-11-29.md L38-L39 | VERIFIED | |
| 14. F12: a1-auditor.md job B (L14-L26) has no recap rule; no "recap" in .claude/, templates/, scripts/ | .claude/agents/a1-auditor.md; Grep `[Rr]ecap` over .claude, templates, scripts, ccbot, tests = no files | VERIFIED | |
| 15. F13: RECAP_INSTRUCTIONS.md not on this branch; "covers the previous trading day" and "holiday = one line and stop" UNVERIFIED | orchestrator copy of origin/claude/project-thread-f64g3k:journal/RECAP_INSTRUCTIONS.md L3, L25 | fixed | L3 quote is verbatim. The step-5 wording is a paraphrase. L25 reads "If the VPS can't be reached or no run happened (holiday, error), say so in one line and stop." |
| 16. F14: `business_days(start, end, holidays)` uses `pd.bdate_range(freq="C", holidays=...)`; `load_holidays()` is cached | ccbot/expiries.py L17-L27 | VERIFIED | |
| 17. F15: scan_calendar window today-35..today+120, refuses from 2028-09-03 | ccbot/expiries.py L91-L100; logs/recurring-issues.md L55 | VERIFIED | 2028-12-31 minus 120 d = 2028-09-02 (Self-check 8) |
| 18. F16: `tickers._next_trading_day` uses weekday < 5 and not in `holidays`, not `early_closes` | ccbot/tickers.py L72-L78 | VERIFIED | |
| 19. Numbers: 17 - 4 - 1 = 12 expected, 11-11..11-27 | computed (rows 7, 9) | VERIFIED | Self-check 1 |
| 20. Numbers: 12 recaps on the branch, same set, 0 missing | request.md L11; logs/audit/2026-11-29.md L38 | VERIFIED (against A1's cited listing; R3 has no shell) | Step 1 has I2 measure it. No test depends on it (fixtures are synthetic). |
| 21. Numbers: 11-21 in 5 reports and 11-26 in 2 = 7 report-days, 5 days running | rows 1, 11 | VERIFIED | |
| 22. Fixture: today 2026-11-29 → previous trading day 2026-11-27 | computed | VERIFIED | Restated with the due time (T1) |
| 23. Fixture: calendar-day mutation gives 17, Mon-Fri-no-holidays gives 13; both fail | computed | VERIFIED | Self-check 11 |
| 24. Fit: no trading effect; journal only; helper has no broker or data access | RECAP_INSTRUCTIONS.md L2-L22; ccbot/expiries.py | VERIFIED | Helper placed in scripts/, ccbot untouched |
| 25. P1 sentence: expected dates "from <start> up to the previous trading day" | RECAP_INSTRUCTIONS.md L3; logs/audit/2026-11-24.md L74, 2026-11-25.md L31 | WRONG | A date-only rule misflags the newest day when A1 runs between 00:00 UTC and the due time. Example: the 2026-11-25 01:40 UTC addendum would list 11-24 as absent, but its recap was due 11-25 10:30 UTC and was committed 10:11 UTC. Fixed rule: recap for trading day D is due at 05:30 America/New_York on D+1, and absent only if now ≥ due and no file exists. |
| 26. P2: helper `expected_recap_dates` in ccbot/expiries.py plus `check_pipeline.py --recaps <branch>` | 01 Proposal 2; 02 AGAINST 2 | fixed | Pure functions in a new scripts/recap_check.py (ccbot unchanged). The script runs its own `git ls-tree`, and any failure or empty listing prints `not checked`. No check_pipeline mode. |
| 27. P3 test: 11-21 and 11-26 not expected, 11-27 expected, 12 dates; mutations killed | computed | VERIFIED | Extended in step 3 (due time, DST, edges, not-checked) |
| 28. Q1 quotes: 2026-11-27.md L33 "due 2026-11-27 10:30 UTC"; 2026-11-29.md L38 "the Saturday run" | logs/audit/2026-11-27.md L33; 2026-11-29.md L38 | VERIFIED | Schedule now known (L3 + orchestrator fact a) |
| 29. Q2: does a holiday run write a one-line file named for the holiday? | RECAP_INSTRUCTIONS.md L25 | fixed | L25 does not say whether a file is written. The script handles both: a file on a non-trading day prints `RECAP EXTRA:` (information), is not counted as present, and changes no absent line (T6). |
| 30. Q3: the first recap on the branch as start needs no stored marker | computed | VERIFIED | Adopted: start = earliest dated file |
| 31. Q4: Trading Days PDF not read | https://www.nyse.com/publicdocs/Trading_Days.pdf | fixed | Read by R3; see rows 4, 6 |
| 32. 02: RI-003 same root cause, occurrence 2 outside the code path; guardrail 007 covers ccbot; follow-up (2) 2028-09-03 | logs/recurring-issues.md L49-L58 | VERIFIED | |
| 33. 02: RI-010 (L120-L132): agent-text-only duty; reports copied the earlier list | logs/recurring-issues.md L120-L132; audit lines in row 1 | VERIFIED | |
| 34. 02: branch reads fail on shallow / single-branch clones and a failed git can read as "none" (RI-009, RI-014) | logs/recurring-issues.md L110-L118, L154-L160 | VERIFIED | |
| 35. 02: 2026-11-20-083.md L18 "due 2026-11-21 10:30 UTC" | logs/audit/2026-11-20-083.md L18 | VERIFIED | |
| 36. 02: 2026-11-25.md L31 late recap 11-23 committed 2026-11-24 23:50 UTC | logs/audit/2026-11-25.md L31 | VERIFIED | |
| 37. 02: RECAP_INSTRUCTIONS.md L3 quote | orchestrator copy L3 | VERIFIED | |
| 38. 02: user's time zone not stated; 10:30 UTC fits US Eastern, UNVERIFIED | orchestrator fact (a); https://time.now/time/change/united-states/?year=2027 | fixed | The person stated US Eastern (2026-11-12, relayed). 05:30 EST (UTC-5) = 10:30 UTC; 05:30 EDT (UTC-4) = 09:30 UTC. time.now: 2027 change "from EST (UTC-5) to EDT (UTC-4)" on "Sunday, March 14, 2027". The code uses zoneinfo America/New_York, no fixed offset. |
| 39. 02: L25 quote "If the VPS can't be reached or no run happened (holiday, error), say so in one line and stop." | orchestrator copy L25 | VERIFIED | |
| 40. 02: "Settled: a holiday leaves no recap file, so A1 must not expect one" | RECAP_INSTRUCTIONS.md L25; request.md L11 | fixed | Not settled by L25 (silent on files). It rests on one observation (no 2026-11-26.md). The conclusion "A1 must not expect one" holds because a holiday is not a trading day. A file there is handled as EXTRA (row 29). |
| 41. 02 FOR 1: Matsui labels 11-27 "半休場" and La Nacion says "no es un día completamente operativo" | https://www.matsui.co.jp/us-stock/holiday_us/; https://lanacion.com.ar/estados-unidos/nueva-york/esta-wall-street-abierto-hoy-en-black-friday-nid28112024 | VERIFIED | Translations checked: 半休場 = "half(-day) closure"; "not a fully operating day" |
| 42. 02 FOR 1: NYSE, mg21, Exame, Moneycab confirm trading with a 1 pm ET close | rows 3, 53, 56, 58 | VERIFIED | |
| 43. 02 FOR 2: 11-24 typed "due Sat 11-22"; later reports carried the list forward | logs/audit/2026-11-24.md L33 .. 2026-11-28.md L33 | VERIFIED | |
| 44. 02 FOR 3: 12 dates from 11-11 to 11-27 (17 calendar, 13 Mon-Fri) | computed | VERIFIED | Self-check 1, 11 |
| 45. 02 AGAINST 1: "Both the New York Stock Exchange (NYSE) and the Nasdaq will be closed on that day" (2025-01-09, National Day of Mourning; article 2025-01-06) | https://www.nasdaq.com/articles/stock-market-will-be-closed-january-9-2025 | VERIFIED | Article dated "January 06, 2025" |
| 46. 02 AGAINST 1: Matsui "上記休場日は変更となる可能性があります" ("the holidays above may change") | https://www.matsui.co.jp/us-stock/holiday_us/ | VERIFIED | |
| 47. 02 AGAINST 1 mitigation: mark such a day "explained, check holidays.json" instead of absent | design (RI-002) | fixed | The day stays `RECAP ABSENT:` (loud). The a1 sentence adds: if a recap says that day was a market closure, keep it listed, quote the line, and open an item to add the date to config/holidays.json. The script never reads recap text (T7). |
| 48. 02 AGAINST 2: "All of the exchange calendars are maintained by user contributions." | https://www.github.com/gerrymanoim/exchange_calendars | VERIFIED | |
| 49. 02 AGAINST 2: a "none" from a failed read would hide a real gap like 11-27 on 11-28 | rows 12, 34 | VERIFIED | Adopted: not checked on any failure (T8-T11) |
| 50. 02 AGAINST 3: Korean "한국 시간 기준 다음날 새벽 3시에 장이 마감된다고 보시면 됩니다." | https://kmoney101.com/2026-%EB%AF%B8%EA%B5%AD%EC%A6%9D%EC%8B%9C%ED%9C%B4%EC%9E%A5%EC%9D%BC-%EF%BD%9C%EB%AF%B8%EA%B5%AD-%EC%A6%9D%EC%8B%9C-%EC%89%AC%EB%8A%94-%EB%82%A0-%EC%A1%B0%EA%B8%B0%ED%8F%90%EC%9E%A5%EC%9D%BC-%ED%95%9C/ | VERIFIED | Translation correct; Self-check 13 |
| 51. 02 AGAINST 3: "A1's daily runs so far have been around 23:00 UTC ... so the risk is small today" | logs/audit/2026-11-24.md L2, L74; 2026-11-25.md L107; 2026-11-26.md L111; 2026-11-28.md L111 | WRONG | A1 runs and addenda were logged at 2026-11-22 02:51, 11-25 01:40, 11-26 02:00, 11-27 01:15 and 11-29 03:57 UTC, all before 10:30 UTC. The risk is real today. Fixed by the due-time rule (row 25, T4). |
| 52. 02 AGAINST 3: DST shifts the due time 10:30 vs 09:30 UTC | https://time.now/time/change/united-states/?year=2027 | VERIFIED | T5 fixture |
| 53. 02 table mg21: "感恩节：11 月 26 日（周四）"; early close 1:00 pm ET on "11 月 27 日（周五..."黑色星期五"）" | https://www.mg21.com/holidays | VERIFIED | Translation correct |
| 54. 02 table La Nacion (2024 article): quotes and translation | La Nacion URL (row 41) | VERIFIED | Dated 2024-11-29; quote continues ", según NYSE." |
| 55. 02 table Matsui: 11-26 休場, 11-27 半休場(※1), "取引時間が短縮(日本時間翌3:00まで)" | https://www.matsui.co.jp/us-stock/holiday_us/ | VERIFIED | |
| 56. 02 table Moneycab: "article year not shown in the fetched text" | https://www.moneycab.com/maerkte/us-eroeffnung-erholung-setzt-sich-fort-verkuerzter-handel-an-black-friday/amp/ | fixed | Quote verbatim; the article is dated 28 November 2025, 20:45. Still used only for the rule. |
| 57. 02 table Kmoney101: "11월 27일 (금): 추수감사절 다음 날, 오후 1시(미국 동부시간)에 폐장" | Kmoney101 URL (row 50) | VERIFIED | |
| 58. 02 table Exame: date line verbatim; footnote fragment; full sentence UNVERIFIED | https://exame.com/invest/mercados/quando-as-bolsas-de-nova-york-fecham-em-2026 | fixed | Longer fragment read: "Os mercados, na sexta-feira, 27 de novembro (emenda do feriado de Ação de Graças), fecharão mais cedo, às 13h", options at 1:15 pm. The rest is still not quoted verbatim, and nothing relies on it. |
| 59. 02: random languages German, Korean, Portuguese; last cycle French, Russian, Dutch | logs/research/2026-11-28.md L9-L12 | VERIFIED | |
| 60. 02 holes: the 5 early closes are trading days and recaps are due for them | config/holidays.json L14; NYSE page | VERIFIED | |
| 61. 02 holes: table ends 2028; don't reuse scan_calendar's forward window; refuse outside `covers` | config/holidays.json L5; ccbot/expiries.py L91-L100 | VERIFIED | Step 2 refuses with a backward window only |

**Totals:** 61 rows checked → **48 VERIFIED as-is**, **13 fixed**, **0 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
None. Nothing was dropped without a replacement. The 13 fixed rows are 4, 6, 15, 25, 26, 29, 31, 38, 40, 47, 51, 56 and 58. Rows 25 and 51 were WRONG and are replaced by the due-time rule.

## Implementation map
Names used below:
- `TABLE` = `ccbot.expiries.load_holidays()` (config/holidays.json).
- Trading day = a date in `business_days(lo, hi, TABLE["holidays"])`. `early_closes` is never subtracted.
- `due(D)` = `datetime.combine(D + 1 day, time(5, 30), tzinfo=ZoneInfo("America/New_York"))`.
- `now` = an aware UTC datetime (`--now` ISO with offset, for tests; default `datetime.now(timezone.utc)`).
- `ET(now)` = `now.astimezone(ZoneInfo("America/New_York")).date()`.
- Weekday text = `("Mon","Tue","Wed","Thu","Fri","Sat","Sun")[d.weekday()]`, never `strftime("%a")` (that is locale-dependent).
- Due time is printed in UTC as `YYYY-MM-DD HH:MM UTC`.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | Measure before building (I2, step 1 of i2). Run `git ls-tree --name-only origin/claude/project-thread-f64g3k journal/recaps/` and `git rev-parse --short origin/claude/project-thread-f64g3k` after `git fetch origin`. Paste both outputs and exit codes in 05. | origin/claude/project-thread-f64g3k | listing in 05 | Prediction: 12 names `journal/recaps/2026-11-11.md` .. `2026-11-27.md` (11-11..13, 16..20, 23..25, 27) and no 2026-11-26.md. If the names or path form differ, I2 stops and writes back to I1. | – |
| 2 | New `scripts/recap_check.py` (read-only, no writes). Pure functions: `parse_listing(names)` → (dates, other_names), with a fullmatch on `(\d{4}-\d{2}-\d{2})\.md` of the basename plus `date.fromisoformat`, and everything else kept as "other". `due(d)`. `recap_status(present, now, table)` → (expected, absent, not_yet_due, extra), where start = min(present), candidates = trading days in [start, ET(now)], expected = those with `now >= due(D)`, not_yet_due = the rest, absent = expected minus present, extra = present dates that are not trading days. Raises `ValueError` naming `covers` when start < covers[0] or ET(now) > covers[1]. `main(argv)`: `--ref <ref>` (required), `--now`. Runs `git rev-parse --short <ref>` and `git ls-tree --name-only <ref> journal/recaps/`. Prints: `RECAP: <ref> @<sha>: expected <n> (<start>..<last expected>), present <n>, absent <n>`; one `RECAP ABSENT: <date> (<Ddd>), due <UTC>` per absent date, else `RECAP ABSENT: none`; `RECAP NOT YET DUE: <date> (<Ddd>), due <UTC>` per such date; `RECAP EXTRA: <date> (<Ddd>)` per extra; `RECAP OTHER: <n> file(s)` when other > 0. On any failure it prints only `RECAP: not checked (<reason>)` and exits 1; a checked run exits 0 (absent days are for the person, not repo errors); usage error exits 2. | TABLE; git tree listing; now | stdout lines, exit 0/1/2 | tests in step 3 | Trading-day rule: 753 of 1,096 days in covers 2026-01-01..2028-12-31 (251 per year, = NYSE Trading_Days.pdf); 12 of 17 days 2026-11-11..11-27 (T1). Due rule: 5 of 5 weekdays map to a Tue-Sat run (Mon→Tue ... Fri→Sat), so 753 of 753 trading days get a due time (T3-T5). Start rule: 1 candidate (min) whenever the listing has ≥ 1 dated file; predicted 12 files (step 1); 0 files → `not checked` (T10). Covers rule: checked for start ≥ 2026-01-01 and ET(now) ≤ 2028-12-31, else `not checked` (T11). |
| 3 | New `tests/test_recap_check.py`. Pure-function fixtures (no git) T1-T7, git temp-repo fixtures T8-T10 (skip when git is absent, `NO_GIT` reason, never counted as a pass), T11 edges, T12 text pin, T13 usage. T1: present = the 12 dates, now 2026-11-29T12:00Z → expected = the 12 dates, absent none; 2026-11-21 and 2026-11-26 in no output line. T2: present = 11 dates (no 11-27), now 2026-11-28T23:00Z → absent == [2026-11-27], line `RECAP ABSENT: 2026-11-27 (Fri), due 2026-11-28 10:30 UTC`. T3: same present, now 2026-11-28T10:29:59Z → absent none, not_yet_due == [2026-11-27]; 10:30:00Z → absent [2026-11-27]. T4: present = the 9 trading days 2026-11-11..11-23 (11-11..13, 16..20, 23), now 2026-11-25T01:40Z → 11-24 not yet due (due 2026-11-25 10:30 UTC), absent [] (the real addendum case). T5 DST: present {2027-03-12}, now 2027-03-16T09:45Z → absent [2027-03-15], line `... (Mon), due 2027-03-16 09:30 UTC`. T6: T1 plus a file 2026-11-26.md → `RECAP EXTRA: 2026-11-26 (Thu)`, absent still none, present count still 12. T7: an absent trading day stays ABSENT however other files are named (the script reads names only). T8: ref missing → only `RECAP: not checked (git ... failed ...)`, exit 1, no `RECAP ABSENT` line. T9: same with a single-branch-like repo (ref not fetched). T10: ref with no dated file → not checked, exit 1. T11: present min 2025-12-31 → not checked; now 2029-01-01T04:59Z (ET 2028-12-31) checked; 2029-01-01T05:00Z (ET 2029-01-01) not checked; tz database missing (monkeypatched ZoneInfoNotFoundError) → not checked, no fixed-offset fallback. T12: a1-auditor.md contains `scripts/recap_check.py --ref origin/claude/project-thread-f64g3k`, "early_closes", "America/New_York" and "never carry forward"; templates/daily-audit.md has the `## Recap branch` section. T13: naive `--now 2026-11-29T12:00` → exit 2, message `--now needs a UTC offset`. | step 2 | test file | `python3 -m pytest tests/test_recap_check.py -q` passes, 0 skips when git is present; full suite green | – |
| 4 | `.claude/agents/a1-auditor.md` job B: new bullet after L22. "Recap branch (item 129, RI-003): after `git fetch origin`, run `python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k` and paste its whole output under "Recap branch". A recap is due only for an NYSE trading day (Mon-Fri, not in config/holidays.json `holidays`; an `early_closes` day is a trading day), at 05:30 America/New_York the next day (journal/RECAP_INSTRUCTIONS.md on that branch: Tue-Sat, previous trading day). Recompute every day; never carry forward the previous report's list or type a date's weekday. Only `RECAP ABSENT:` lines go under "For the person"; `RECAP NOT YET DUE:` and `RECAP EXTRA:` are information. `RECAP: not checked (...)` is reported as not checked, never as none. If a recap says an absent day was a market closure, keep the day listed, quote the line, and open an item to add the date to config/holidays.json." | a1-auditor.md | edited agent text | T12 text pin; I3 reads the sentence against T1-T13 (Self-check, rule text vs fixtures) | – |
| 5 | `templates/daily-audit.md`: add a `## Recap branch (item 129)` section after `## Log integrity`, with a comment: "paste the whole `scripts/recap_check.py` output; `not checked` is never written as none". | template | edited template | T12; `python3 -m pytest tests/test_pipeline_check.py -q` stays green (the INBOX gate reads `## Inbox` only, check_pipeline.py L614-L617) | – |
| 6 | `scripts/probe_guardrails.py` PROBES: add `RI-003-129-holidays`. File: scripts/recap_check.py. Anchor: the exact `business_days(...)` call line with `table["holidays"]`. Replacement: the same call with `None` (bare Mon-Fri). test_file tests/test_recap_check.py, target T1. Per a1-auditor.md L36, 05 must show this entry HOLDS. | step 2, 3 | one PROBES entry | `python3 scripts/probe_guardrails.py --ref HEAD` shows `RI-003-129-holidays` HOLDS; existing probes unchanged | – |
| 7 | Mutants (I2 in 05, re-run by I3). M1 holidays dropped (Mon-Fri) → T1 fails (11-26 absent). M2 calendar days → T1 fails (5 extra absent). M3 `early_closes` added to closed → T2 fails. M4 fixed `timedelta(hours=-5)` instead of zoneinfo → T5 fails. M5 `>` instead of `>=` at due → T3 at 10:30:00 fails. M6 a git failure prints `RECAP ABSENT: none` → T8 fails. M7 `strftime("%a")` under a non-English locale → T2 line check fails, or the row is marked not run if no such locale is installed. Each run uses `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX`, with a BASE row exit 0 and the same ids (RI-015, RI-016). | step 2, 3 | mutant table in 05/06 | each Mn KILLED by its named test; `Mutant rows:` count from the table (RI-006) | – |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| config/holidays.json (`load_holidays`, step 2) | file missing or unreadable | `RECAP: not checked (config/holidays.json unreadable (<error class>))`, exit 1 |
| `covers` range (step 2) | start < 2026-01-01 or ET(now) > 2028-12-31 | `RECAP: not checked (holiday table covers 2026-01-01..2028-12-31; add NYSE dates for <year>)`, exit 1; never Mon-Fri fallback |
| recap ref (`git rev-parse` / `git ls-tree`, step 2) | ref missing (single-branch clone, not fetched), git missing, non-zero exit | `RECAP: not checked (git <cmd> failed: <first stderr line or exit n>)`, exit 1; never `RECAP ABSENT: none` |
| dated recap files (listing) | 0 names matching `YYYY-MM-DD.md` | `RECAP: not checked (no journal/recaps/<date>.md on <ref>)`, exit 1 (start not computable) |
| file name not a valid date (e.g. README.md, 2026-02-30.md) | not a dated recap | counted in `RECAP OTHER: <n> file(s)`; never parsed into a date |
| recap file on a non-trading day (holiday one-liner, weekend) | not expected | `RECAP EXTRA: <date> (<Ddd>)`, information; not counted as present |
| tz database for America/New_York | `ZoneInfoNotFoundError` | `RECAP: not checked (no tz data for America/New_York)`, exit 1; never a fixed UTC offset |
| `--now` (tests) | naive datetime (no offset) | usage error, exit 2: `--now needs a UTC offset` (T13) |
| unscheduled closure not in holidays.json (e.g. 2025-01-09 type) | table says trading day | stays `RECAP ABSENT:`; A1 quotes the recap's line and opens an item to add the date (step 4) |

## Self-check
Every rule is checked with `absent iff D is a trading day, start ≤ D ≤ ET(now), now ≥ due(D), D not present`.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1 Expected 11-11..11-27 | calendar - weekend - holidays | 27 - 11 + 1 = 17; weekend 11-14, 15, 21, 22 = 4; holiday 11-26 = 1; 17 - 4 - 1 = 12 (11-27 early close kept) | pass, T1 = 12 |
| 2 Yearly counts vs NYSE PDF | weekdays - holidays | 2026: Jan 1 Thu, 365 = 52 w + 1 d (Thu) → 261 - 10 = 251. 2027: Jan 1 Fri, 52 w + 1 d (Fri) → 261 - 10 = 251. 2028: Jan 1 Sat, 366 = 52 w + 2 d (Sat, Sun) → 260 - 9 = 251. Sum 753 of 1,096 | pass, = PDF 251/251/251 |
| 3 Monthly counts vs NYSE PDF | weekdays - holidays | Nov 2026 (Nov 1 Sun): 21 - 1 = 20; Dec 2026 (Dec 1 Tue): 23 - 1 = 22; Nov 2027 (Mon): 22 - 1 = 21; Dec 2027 (Wed): 23 - 1 = 22; Nov 2028 (Wed): 22 - 1 = 21; Dec 2028 (Fri): 21 - 1 = 20 | pass, = PDF 20/22/21/22/21/20 |
| 4 Due in UTC | 05:30 local - offset | 2026-11-28: EST UTC-5 → 05:30 + 5 h = 10:30 UTC (= audit "10:30 UTC"); 2027-03-16: EDT UTC-4 (from 2027-03-14) → 09:30 UTC | pass |
| 5 Boundary T3 | now ≥ due(11-27) = 2026-11-28 10:30 UTC | 10:29:59 < 10:30 → not yet due; 10:30:00 ≥ 10:30 → absent if no file | pass |
| 6 Real addendum T4 | 11-24 due 2026-11-25 10:30 UTC vs now 01:40 UTC; 11-23 due 2026-11-24 10:30 UTC | 01:40 < 10:30 → 11-24 not yet due (old rule would flag it; recap came 10:11 UTC); 11-23 due ≤ now, file committed 11-24 23:50 < 11-25 01:40 → present; 9 trading days 11-11..11-23 = 3 + 5 + 1 | pass |
| 7 DST T5 | now 2027-03-16 09:45 UTC ≥ due(03-15) 09:30 UTC | 09:45 ≥ 09:30 → absent 2027-03-15. M4 fixed UTC-5 gives 10:30: 09:45 < 10:30 → not yet due → T5 fails → killed. 2027-03-12: day 71, 70 mod 7 = 0 → Fri (Jan 1 Fri); 03-15 Mon; no 2027 holiday in March before 03-26 | pass |
| 8 scan_calendar refusal (F15) | covers end - 120 d | 2028-09-02 + 28 (to 09-30) + 31 + 30 + 31 = 120 → 12-31; 09-03 + 120 = 2029-01-01 > covers | pass, refuses from 09-03 |
| 9 Upper edge T11 | ET(now) ≤ 2028-12-31 | 2029-01-01 04:59 UTC - 5 h = 2028-12-31 23:59 EST → checked; 05:00 UTC → 2029-01-01 00:00 → not checked | pass |
| 10 Lower edge T11 | start ≥ 2026-01-01 | 2025-12-31 < 2026-01-01 → not checked | pass |
| 11 Mutants M1-M3 | T1/T2 outcomes | M2 calendar: 17 expected, absent 11-14, 15, 21, 22, 26 = 5 ≠ 0. M1 Mon-Fri: 13 expected, absent 11-26 = 1 ≠ 0. M3 early close closed: T2 absent [] ≠ [11-27] | all killed |
| 12 Weekdays | day-of-year from 2026-01-01 Thu | 11-26: 304 + 26 = 330, (330 - 1) mod 7 = 0 → Thu; 11-21 = Thu - 5 → Sat; 11-22 Sun; 11-23 Mon; 11-27 Fri; 11-28 Sat; 11-29 Sun; 11-11 = 11-26 - 15 → Wed | pass (row 9) |
| 13 Asian-time quotes | 13:00 EST + 5 h = 18:00 UTC; + 9 h (KST/JST) | 18:00 + 9 = 27:00 → 03:00 next day | pass (rows 50, 55) |
| 14 Totals | as-is + fixed + removed = rows | 48 + 13 + 0 = 61 | pass |

Rule text vs fixtures (item 121), clauses of the step 4 sentence and the step 2 output lines:
- "due only for an NYSE trading day (Mon-Fri, not in `holidays`)": T1 (11-21 Sat, 11-26 holiday never listed) holds; M1/M2 kill it.
- "an `early_closes` day is a trading day": T2 holds (11-27 absent); M3.
- "at 05:30 America/New_York the next day": T3 (boundary), T4 (real addendum), T5 (DST) hold; M4/M5.
- "Recompute every day; never carry forward": the script keeps no state and its output is a function of (listing, now). T1 vs T2 (one file removed → one ABSENT line) holds.
- "never ... type a date's weekday": T2/T5 assert `(Fri)` / `(Mon)` from code; M7 holds or is marked not run.
- "Only `RECAP ABSENT:` lines go under For the person; NOT YET DUE / EXTRA are information": T3 and T6 hold (absent unchanged by those lines). The where-to-copy part is process; T12 pins the text.
- "`not checked` ... never as none": T8, T9, T10, T11 hold; M6.
- "If a recap says an absent day was a market closure, keep the day listed": T7 holds (the script reads names only, so the day stays ABSENT). The quote-and-open-item part is a process clause, pinned by T12.
- Exit codes (0 checked, 1 not checked, 2 usage): T1 (0), T8 (1), T13 (2) hold.

Log line: not written by R3. R3 has no shell. After check_handoff, the orchestrator runs `python3 scripts/check_pipeline.py --log R3 129 "<as-is> verified, <fixed> fixed, <removed> removed | READY"` with the counts copied from the script output (item 045).

`check_handoff output (run by the orchestrator 2026-11-29 23:43 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 61
totals line: 61 rows -> 48 as-is, 13 fixed, 0 removed
PASS
```
