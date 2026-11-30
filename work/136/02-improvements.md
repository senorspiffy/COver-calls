# 02 Improvements - 136
## What past logs say
- RI-003 (logs/recurring-issues.md L50) lists this item by name: "Summary-span and fixture follow-ups -> 136". It is not a new occurrence (request.md). The guardrail for occurrence 2 is 129's `business_days` over config/holidays.json. M1/M2/M3 were killed by T1/T2 (129/05, quoted in RI-003).
- RI-002 (L24-L47) is the pattern for (b). A value that cannot be computed must be named, never turned silently into a result. The pandas traceback is loud, not silent, so it is not an RI-002 occurrence. But it skips the defined `RECAP: not checked (...)` line that A1 is told to paste (tests/test_recap_check.py L32-L41). R1 F15 names the real RI-002 risk: a holiday string pandas reads as NaT would be ignored by numpy (R1 F14).
- RI-008 (L103-L108): the project declares Python >= 3.10, and tests run on 3.13. R1 F11 shows `date.fromisoformat` accepts more forms on 3.11+ than on 3.10, so a check built only on `fromisoformat` does not behave the same on every supported version (AGAINST 2).
- RI-016 (L169-L175) and RI-015 (L162-L167): the mutants in R1 Q3 have to go through scripts/mutants.py with a BASE row and `PYTHONDONTWRITEBYTECODE=1`.
- 129's R2 (work/129/02-improvements.md, Holes) asked for "not checked, never none" on every failed read. 136 extends that to a malformed `holidays` entry.
- **Correction to R1 Q1 (re-read on this checkout).** `ccbot/bot.py` L165 does not pass raw strings. It parses first: `holidays = [dt.date.fromisoformat(h) for h in expiries.load_holidays()["holidays"]]`, and L166 passes those `date` objects to `business_days`. Only `scan_calendar` (ccbot/expiries.py L100) passes the raw strings from the table. So the repo already has a precedent for R1's option 2 (FOR 1).
- **Existing suite coverage of the real file (re-read).** tests/test_calendar.py L74-L77 (`_table`) parses every `holidays` and `early_closes` entry with `D.fromisoformat`. L80-L85 (`test_holiday_table_matches_nyse`) compares the result to a hard-coded set of 29 dates. So a malformed date in the real config/holidays.json already fails the suite. (b) only protects a run against a config that was edited without running the suite (AGAINST 1).
- **Defined legs with no test (re-read).** `test_holidays_unreadable_not_checked` (tests/test_recap_check.py L339-L347) has only the `OSError` and `JSONDecodeError` legs. The `TypeError` leg (R1 F7) and the `KeyError` leg (table without `covers` or `holidays`) of the `except` at scripts/recap_check.py L159 have no test.

## 3 ways FOR
1. **Validate by using the values you validated: parse once and pass the `date` objects (R1 Q1, option 2).**
   - Reasoning chain: inside the existing `try` (scripts/recap_check.py L155-L160), build `hol = [date.fromisoformat(x) for x in table["holidays"]]` and hand `recap_status` a table whose `holidays` is `hol` (for example `{**table, "holidays": hol}`). `recap_status`'s signature and the existing `_status` test helper (L52-L53) then stay as they are.
   - Why this is better than "check, then pass the strings": the value pandas receives is the exact value that was checked. R1 F15 (does pandas read `"20261126"` or `"2026-W48-4"` as the same day, or as NaT?) then no longer matters on any Python version. `business_days`'s docstring already says "iterable of dates" (ccbot/expiries.py L18), and bot.py L165-L166 already works this way (correction above).
   - It also settles R1 Q2 with no extra code. A bare string `holidays` is iterated one character at a time, and `fromisoformat("2")` should raise `ValueError`. That last point is UNVERIFIED (not run, no shell), so I2 has to pin it with a fixture leg (`"holidays": "2026-11-26"`) if R3 keeps it.
2. **Pin the span on both endpoints, with a weekend leg and a holiday leg, and record the one equivalent mutant.**
   - The weekend leg uses R1's numbers (re-derived, they hold). Files {2026-11-21 Sat, 2026-11-27} at now 2026-11-30T15:00:00+00:00 give the whole output:
     - `expected 4 (2026-11-23..2026-11-27), present 1, absent 3`
     - three ABSENT lines (11-23, 11-24, 11-25, each due the next day at 10:30 UTC)
     - `RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, no file yet`
     - `RECAP EXTRA: 2026-11-21 (Sat)`
   - The holiday leg: files {2026-11-26, 2026-11-27} at the same now give `expected 1 (2026-11-27..2026-11-27), present 1, absent 0` and `RECAP EXTRA: 2026-11-26 (Thu)`. The existing `test_holiday_file_is_extra` (L158-L174) never puts the holiday first, so it cannot catch this.
   - Assert the whole `out` list, in the style of L91, L262 and L347. Also assert that the span's first date is in `r["expected"]` and not in `r["extra"]`.
   - Mutants: `r['start']` put back is killed by both legs (R1 Q3). `r['candidates'][0]` is an equivalent mutant whenever `exp` is non-empty, because `expected` is a leading run of `candidates` (R1 F2). List it in 04 as EQUIVALENT so I3 does not chase it.
3. **Pin every defined `not checked` leg of the `_check` `try`, using the existing monkeypatch helper, and both defined lines in full.**
   - Extend `test_holidays_unreadable_not_checked` with legs where `load_holidays` returns a table instead of raising (R1 F9: monkeypatch it, never write config/holidays.json; it is `functools.cache`d). Each leg asserts `code == 1` and `out == ["RECAP: not checked (config/holidays.json unreadable (<Name>))"]`. The legs:
     - `ValueError`: one `holidays` entry is `"2026-13-01"` (request (b); I3 P4 gave a traceback on today's code, so this leg kills the "no holiday validation" mutant).
     - `TypeError`: `covers` is `[1, 2]` (I3 P3, measured), and a non-string `holidays` item such as `20261126`. That second one reaches the same leg only after (b), so it also kills the mutant.
     - `KeyError`: a table with no `holidays` key. It is defined at L159 and no test covers it. It costs one parametrize row.
   - `(none due)`: files {2026-11-30}, now 2026-11-30T15:00:00+00:00. Re-derived: candidates [11-30], due 2026-12-01 10:30 UTC > now, so expected is empty. Assert the three lines in R1 F8 as the whole output, with exit 0.
   - This gives each defined line in `report_lines` and `_check` at least one exact-output test, which is the request's "Done" ("both defined lines pinned").

## 3 ways AGAINST
1. **(b) mostly guards a case the suite already catches, and leaves the trading path's copy of the same gap open.**
   - Reasoning chain: a malformed date in the real config/holidays.json already errors in `tests/test_calendar.py::_table` (L77, `D.fromisoformat`) and fails `test_holiday_table_matches_nyse` (L80-L85). So the traceback only happens when A1 runs recap_check against a config someone edited without running the suite. The request's Evidence says real data is not affected today.
   - `scan_calendar` (ccbot/expiries.py L100) hands the same raw strings to pandas, so the same bad entry would still end the paper scan in a traceback. Changing ccbot is outside this item's scope (01 "Fit": nothing in ccbot/ or the trading path changes), and it should stay outside.
   - Cost of leaving it: someone could read "136 validates holidays" as covering the bot. 05 should say in one line that only recap_check is covered and that `scan_calendar` still passes raw strings. That is a possible follow-up, not part of this item.
2. **`fromisoformat` alone does not give the same result on Python 3.10 and 3.11+ (RI-008).**
   - Reasoning chain: on 3.11+ `date.fromisoformat` accepts `"20261126"` and `"2026-W48-4"`. On 3.10 it accepts only YYYY-MM-DD (R1 F11, docs.python.org). If I1 builds the request literally (check with `fromisoformat`, then pass the strings), the same config gives `not checked (... ValueError)` on 3.10, while on 3.13 pandas receives a string whose reading is UNVERIFIED (R1 F15). That second case is the silent-NaT RI-002 shape.
   - The suite would not see this. `_table` (test_calendar.py L77) also parses with `fromisoformat`, so on 3.13 `"20261126"` equals `D(2026, 11, 26)` and the NYSE test passes.
   - Mitigation: FOR 1 (pass the parsed dates) removes the pandas question. If R3 also wants the same verdict on every version, add a round-trip test: `date.fromisoformat(x).isoformat() == x`, otherwise raise `ValueError` inside the `try` (R1 Q1 option 1). Every real entry is already in YYYY-MM-DD form, so 0 real rows change. Applying it to `covers` as well is R3's call. Its fixture (`"20261126"` gives `ValueError` on 3.13) would kill a "no round-trip" mutant on any version.
3. **Pinning the reason text cements a misleading word.**
   - Reasoning chain: `covers: [1, 2]` and `"2026-13-01"` are both in a file that parses as valid JSON, yet the pinned line says `config/holidays.json unreadable (TypeError)` / `(ValueError)`. A person who reads "unreadable" will look for a JSON syntax error or a missing file, not a bad value.
   - The request fixes this exact text ("Done looks like"), and A1's rule (L32-L41) pastes the whole output, so changing the word is out of scope here. But once three or four new exact-output legs pin it, any later rewording (for example to `invalid`) means editing every leg, plus A1 text that may quote it.
   - Cost: small, and the item should accept it. Recorded so that R3 does not also add new wording. If the person wants clearer wording, that is a separate EFFICIENCY item.

## Findings by language
Random languages this cycle: none (N/A)
Languages: N/A (no new external claims). 136 is an EFFICIENCY change inside this repo: which list element starts a printed span, a validation step on dates already in config/holidays.json, and test fixtures. It adds or changes no fee, market rule or statistic. The only outside facts (Python `date.fromisoformat` forms by version, pandas/numpy holiday handling, NYSE 2026-11-26/27) are already sourced in 01 F11-F16, and this review adds none. Everything new here is a repo re-read (bot.py L165, test_calendar.py L74-L85, tests/test_recap_check.py L339-L347) or a re-derivation of R1's arithmetic.

| Language | For / against / holes found | Source (original URL) | Original quote | English translation |
|---|---|---|---|---|
| All 7 | N/A (no new external claims) | - | - | - |

## Holes to watch out for (summary)
- **"No Saturday or holiday in a summary span" applies to the endpoints only.** The wanted span `2026-11-23..2026-11-27` contains the holiday 11-26, and the existing `2026-11-11..2026-11-27` contains weekends. So I1 should word the test as "both span dates are expected trading days (in `r["expected"]`, not in `r["extra"]`)". A literal "no non-trading day inside the span" assertion would fail on correct output.
- **Check what you pass.** If the strings are validated and then passed on unchanged, R1 F15 stays open. Prefer FOR 1 (parsed `date` objects, as in bot.py L165-L166).
- **The TypeError leg from `holidays` exists only after (b).** On today's code `list(table["holidays"])` accepts `[20261126]`. Use that leg as the mutant killer, and keep `covers: [1, 2]` as the measured baseline (I3 P3).
- **A bare-string `holidays`** (`"2026-11-26"`) splits into characters. Under FOR 1 each character goes through `fromisoformat`. Pin that it gives `ValueError` (UNVERIFIED until run).
- **Mutants:**
  - `r['start']` put back: must be killed by both span legs.
  - holiday validation removed: must be killed by the `"2026-13-01"` leg and the `[20261126]` leg.
  - `r['candidates'][0]`: EQUIVALENT. Name it, don't count it as a survivor.
  - Run them with scripts/mutants.py (BASE row, sha256, `PYTHONDONTWRITEBYTECODE=1`; RI-015/RI-016).
- **Never write config/holidays.json in a test.** Monkeypatch `rc.expiries.load_holidays` (cached, R1 F9). A cached real table must not leak into the next test, so patch the module attribute and do not call `cache_clear` on the real loader mid-suite.
- **Due times in fixtures** use EST (UTC-5) for late November and early December: 10:30 UTC. Do not reuse the 09:30 UTC daylight-saving value from `test_dst_due_0930_utc`.
- **Scope note for 05:** `scan_calendar` (ccbot/expiries.py L100) still passes raw holiday strings. This item leaves it unchanged.

Log fields: 3 for / 3 against | languages: N/A
