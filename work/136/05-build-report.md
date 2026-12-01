# 05 Build report - 136
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri

Build part, committed together with the code (item 053). Mutants and the full suite run at this commit's sha and are added in the next commit.

## Changes made (file: what changed)
- scripts/recap_check.py
  - Module docstring: added "The summary span runs from the first to the last expected day; start only bounds the candidates." (04 Files 1).
  - `report_lines`: docstring gains "The summary span is the first..last expected trading day, or `none due`."; span line is now `span = f"{exp[0].isoformat()}..{exp[-1].isoformat()}" if exp else "none due"` (L112).
  - `_check`: docstring gains "holidays are parsed once and the parsed dates are what business_days receives; the cached table is never altered."; the `try` block (L158-L165) is now, in 04's order: `table = expiries.load_holidays()`, `_lo, _hi = (date.fromisoformat(x) for x in table["covers"])`, `if not isinstance(table["holidays"], list): raise TypeError("holidays is not a list")`, `hol = [date.fromisoformat(x) for x in table["holidays"]]`. The except tuple and message are unchanged. The call is `r = recap_status(files, now, {**table, "holidays": hol}, tz)`; nothing assigns into `table`. Naming choice (04 allowed it): `_lo, _hi`.
- tests/test_recap_check.py
  - `import re` (C4).
  - `NOV30`, `SPAN` (the 04 regex) module constants.
  - `test_span_starts_at_first_expected_weekend` (T-weekend, S1 6 lines plus `expected[0]` / `extra` asserts), `test_span_starts_at_first_expected_holiday` (T-holiday-first, S3 4 lines), `test_span_sweep_november_2026` (T-sweep, 27 starts, `moved == 8`), `test_span_none_due` (T-none-due, S4 3 lines).
  - `_bad_table(leg)` helper (fresh `json.loads` of config/holidays.json, then the leg's edit; the file and the cached dict are never written) and `BAD_LEGS` (the 10 legs of 04's table, ids = leg names); `test_holidays_table_bad_not_checked[<leg>]` asserts code 1 and the whole one-line output.
  - `test_holidays_cache_not_altered` (T-noleak with C1's whole-value equality: `is before`, `before == json.loads(file)`, every holiday a str).
  - Existing tests unchanged.

## Connectivity check
- [x] every new function/rule is used: `_bad_table` and `BAD_LEGS` are used by `test_holidays_table_bad_not_checked`; `NOV30`/`SPAN` by the span tests; `hol` is passed to `recap_status`; `_lo, _hi` exist only to force the two-item unpack (04 Files 1 says so; their use is the ValueError/TypeError they raise).
- [x] every input has a source, every output has a consumer: `hol` comes from the cached table; the span goes to the summary line A1 pastes (`A1_RECAP`); a validation failure goes to the `RECAP: not checked (...)` line, exit 1.
- [x] every branch ends in a defined result: not a list -> TypeError -> not checked; bad item -> ValueError/TypeError -> not checked; missing key -> KeyError -> not checked; covers count != 2 -> ValueError -> not checked; `exp` empty -> `none due`. Each has a named test.
- [x] no leftover TODOs or unused files.
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`): 38 hits, none new or changed (ccbot/ untouched: `git diff --stat -- ccbot/` printed nothing). The same pattern on the two changed files gives 2 hits, both pre-existing unchanged lines: recap_check.py L50 (`rest is not None and "/" not in rest`, a non-match becomes `other`, never a date) and L148 (`now.tzinfo is not None and ...`, a naive time returns None -> usage error 2). No dataclass numeric default and no `>`/`<` NaN test added (no float in this change).
