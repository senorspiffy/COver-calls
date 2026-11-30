# 04 Build plan - 136
Fit verdict: FIT WITH CHANGES

Fit check. Item 136 suits the ~$3k account because it changes no trading path. ccbot/, config/, .claude/ and templates/ are untouched, and config/holidays.json is only read. The change is a read-only audit script (scripts/recap_check.py) and its tests, so there is no capital, cap or order effect. It does not conflict with existing code:
- `recap_status`'s signature stays, so the test helper `_status` (tests/test_recap_check.py L52-L53) still passes the raw cached table, and pandas still accepts the strings.
- `business_days` already receives parsed `date` objects from ccbot/bot.py L165-L166, so FOR 1 sends pandas the same kind of input the bot already sends.
- No rule text the person or A1 follows mentions the span. A grep over .claude/**, templates/*.md and journal/** for `expected N (`, `summary span` and `earliest dated` finds 0 hits. The a1-auditor recap rule (`A1_RECAP`, pinned by `test_recap_rule_texts`) says "paste the whole output" and is unchanged. So no 001-type rule text needs an update and no request is opened.

The plan keeps 03's map (steps 1-7 and additions A-D). It makes four changes, C1-C4, listed under Extra research.

## Extra research (with sources)
1. **The cache leak is a silent RI-002 shape, not only a traceback (strengthens 03 addition C).** 03 says that a `date` leaked into the cached table would make ccbot/bot.py L165 raise TypeError. There is a second reader. ccbot/tickers.py L74-L76 `_next_trading_day` builds `closed = set(load_holidays()["holidays"])` and tests `d.isoformat() in closed`. With `date` objects in the cache, no string ever matches, so 2026-11-26 would be treated as a trading day **silently**, with no exception. The Python docs say the cache "keeps references to the arguments and return values until they age out of the cache or until the cache is cleared", and that `functools.cache` "Returns the same as `lru_cache(maxsize=None)`" (https://docs.python.org/3/library/functools.html). Every caller therefore shares one dict, and a mutation lasts for the whole process. → **C1**: T-noleak compares the whole cached value with a fresh read of the file, not only `isinstance(x, str)` on `holidays`. A mutation of `covers` or `early_closes` is caught the same way.
2. **Absent-case gaps in 03's own Missing inputs table (step 1a).** Three cases are listed there with an outcome but have no leg in step 4:
   - the `covers` key absent (claimed `KeyError`);
   - `covers` with fewer than 2 items (claimed `ValueError`; only the 3-item case has a leg);
   - `holidays` = JSON `null` (claimed `TypeError`; null is the JSON form of "absent value").

   → **C2**: add legs `no-covers-key` (KeyError), `covers-1` (`["2026-01-01"]` → ValueError, "not enough values to unpack") and `holidays-null` (`None` → `isinstance(None, list)` False → TypeError). The exception types are the same on 3.10 and 3.11+:
   - tuple unpacking raises ValueError for both too many and too few values (Python reference, assignment statements: https://docs.python.org/3/reference/simple_stmts.html#assignment-statements);
   - `fromisoformat` raises TypeError for a non-str (03 row 12, CPython sources).
3. **Compound checks (items 114, 125).** The build adds one `not` (in `if not isinstance(...)`) in `_check`. The span line in `report_lines` has an IfExp test (`... if exp else "none due"`). Both are conjunct keys under scripts/conjuncts.py rules c3 and c7 (scripts/conjuncts.py docstring L18-L28). 03's mutant list has no row for either. → **C3**: mutants M136-6 and M136-7 (below), plus the conjuncts paste.
4. **Test-file import.** T-sweep uses `re.search`, and tests/test_recap_check.py does not import `re` today (L3-L11). → **C4**: add `import re`.

No better data source applies: the input is the repo's own config/holidays.json. The NYSE and Nasdaq calendar sources are already in 03 (rows 16-17).

## Files to create/change
1. `scripts/recap_check.py`
   - Module docstring after L10-L11 ("Start = the earliest dated recap file on the ref."): add "The summary span runs from the first to the last expected day; start only bounds the candidates."
   - `report_lines`. Add to the docstring: "The summary span is the first..last expected trading day, or `none due`." Change the body from L110 to `span = f"{exp[0].isoformat()}..{exp[-1].isoformat()}" if exp else "none due"`.
   - `_check`. Inside the existing `try` (L155-L160), in this order:
     ```
     table = expiries.load_holidays()
     lo, hi = (date.fromisoformat(x) for x in table["covers"])
     if not isinstance(table["holidays"], list):
         raise TypeError("holidays is not a list")
     hol = [date.fromisoformat(x) for x in table["holidays"]]
     ```
     The except tuple `(OSError, ValueError, KeyError, TypeError)` and the message stay as they are. L166 becomes `r = recap_status(files, now, {**table, "holidays": hol}, tz)`. Never assign into `table`. Add to the docstring: "holidays are parsed once and the parsed dates are what business_days receives; the cached table is never altered." (`lo, hi` are unused after the check. A `# noqa` or `_lo, _hi` naming is the builder's choice, and either is fine.)
2. `tests/test_recap_check.py`
   - `import re` (C4).
   - `test_span_starts_at_first_expected_weekend` (T-weekend): files {2026-11-21, 2026-11-27}, now `2026-11-30T15:00:00+00:00`, `_fake_git`. Asserts code 0, the whole `out` == 03 Self-check S1 (6 lines), `r["expected"][0] == D("2026-11-23")` and `D("2026-11-21") in r["extra"]`.
   - `test_span_starts_at_first_expected_holiday` (T-holiday-first): files {2026-11-26, 2026-11-27}, same now. The whole `out` == S3 (4 lines).
   - `test_span_sweep_november_2026` (T-sweep): s over 2026-11-01..11-27 (27 dates), files {s, 2026-11-27}, same now. For each s, `out[0]`'s span is parsed with `re.search(r"\((\d{4}-\d{2}-\d{2})\.\.(\d{4}-\d{2}-\d{2})\)")`, and the test asserts:
     - first == `min(r["expected"])`;
     - `first.weekday() < 5`;
     - `first.isoformat() not in` the cached table's `holidays`;
     - last == 2026-11-27;
     - the number of s with first != s `== 8`.
   - `test_span_none_due` (T-none-due): files {2026-11-30}, same now. Code 0, whole `out` == S4 (3 lines).
   - `test_holidays_table_bad_not_checked`, parametrized over 10 legs. Each table is built from a fresh `json.loads((REPO / "config" / "holidays.json").read_text(encoding="utf-8"))` and then edited. The file is never written and the cached dict is never edited. `monkeypatch.setattr(rc.expiries, "load_holidays", lambda: tbl)`, `_fake_git(TWELVE)`, now `2026-11-29T12:00:00+00:00`. Each leg asserts `code == 1` and `out == ["RECAP: not checked (config/holidays.json unreadable (<Name>))"]`. Legs (id → Name):

     | Leg | Table edit | Name |
     |---|---|---|
     | `holiday-month-13` | 2026-11-26 → `"2026-13-01"` | ValueError |
     | `holiday-int` | 2026-11-26 → `20261126` | TypeError |
     | `holidays-str` | `"holidays": "2026-11-26"` | TypeError |
     | `holidays-empty-str` | `"holidays": ""` | TypeError |
     | `holidays-null` (C2) | `"holidays": None` | TypeError |
     | `no-holidays-key` | key deleted | KeyError |
     | `covers-int` | `"covers": [1, 2]` | TypeError |
     | `covers-3` | three dates | ValueError |
     | `covers-1` (C2) | `["2026-01-01"]` | ValueError |
     | `no-covers-key` (C2) | key deleted | KeyError |

   - `test_holidays_cache_not_altered` (T-noleak, C1): `before = rc.expiries.load_holidays()`, then `main` on TWELVE at `2026-11-29T12:00:00+00:00` (`_fake_git`, exit 0, and `out` equals the 2 lines of `test_twelve_recaps_none_absent`). Then it asserts:
     - `rc.expiries.load_holidays() is before`;
     - `before == json.loads((REPO / "config" / "holidays.json").read_text(encoding="utf-8"))`;
     - `all(isinstance(x, str) for x in before["holidays"])`.

   Existing tests are unchanged. Their span asserts (L91, L106, L262) start on trading days, so `exp[0]` == start.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

I2 runs these:
1. `python3 -m pytest -q tests/test_recap_check.py`, then the full suite `python3 -m pytest -q`. No existing test changes outcome.
2. `python3.11 -m py_compile scripts/recap_check.py tests/test_recap_check.py`, where python3.11 is available (RI-008).
3. Mutants through `scripts/mutants.py`, with the BASE row at exit 0, the same ids in every row, sha256 against the build, and `PYTHONDONTWRITEBYTECODE=1` plus a fresh `PYTHONPYCACHEPREFIX` with the env line pasted (RI-015, RI-016). The rows and the tests expected to kill each one:

   | Mutant | Change | Expected kill |
   |---|---|---|
   | M136-1 | span `exp[0]` → `r['start']` | T-weekend, T-holiday-first, T-sweep |
   | M136-2 | `hol = list(table["holidays"])`, no parse | `holiday-month-13` (pandas traceback), `holiday-int` |
   | M136-3 | `isinstance` check removed | `holidays-empty-str` (03 S9: exit 0), `holidays-str`, `holidays-null` |
   | M136-4 | `table["holidays"] = hol`, then pass `table` | T-noleak |
   | M136-5 | covers back to `[date.fromisoformat(x) for x in table["covers"]]` | `covers-3`, `covers-1` (unpack error raised later in `recap_status`, outside the try) |
   | M136-6 (C3) | `if not isinstance(...)` → `if isinstance(...)` (`not` drop) | `test_twelve_recaps_none_absent` and every `main` test on the real table (real list → TypeError → not checked) |
   | M136-7 (C3) | span IfExp `if exp` → `if not exp` (negate) | T-weekend (`none due` with 4 expected); T-none-due (IndexError on `exp[0]`) |

   EQUIVALENT rows:
   - M136-E1: `r['candidates'][0]` for `exp[0]`. `exp` is a prefix of `candidates` (03 S6).
   - M136-E2: pass `table` instead of `{**table, "holidays": hol}`. On YYYY-MM-DD data the same 29 dates are excluded either way (03 step 6).
4. `python3 scripts/conjuncts.py scripts/recap_check.py _check --lines A-B`, with A-B = the built `try` block, and `python3 scripts/conjuncts.py scripts/recap_check.py report_lines --lines S-S`, with S = the built span line. Run each command once as is and once with `--check work/136/05-build-report.md`, and paste both outputs whole and fenced.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: span = `exp[0]..exp[-1]`, or `none due` | Files 1, `report_lines` body; mutants M136-1, M136-7 |
| Step 1: `report_lines` docstring and module docstring sentences | Files 1 (both sentences verbatim from 03) |
| Step 1 Feasibility: 27 of 27 starts give a trading-day first date, 8 move | T-sweep (`moved == 8`) |
| Step 2: T-weekend, T-holiday-first, T-sweep | Files 2, first three tests |
| Step 3: covers two-item unpack (addition B) | Files 1 `_check`; legs `covers-3`, `covers-1`; M136-5 |
| Step 3: holidays must be a list (addition A) | Files 1 `_check`; legs `holidays-str`, `holidays-empty-str`, `holidays-null`; M136-3, M136-6 |
| Step 3: parse holidays once (FOR 1) | Files 1 `_check`; legs `holiday-month-13`, `holiday-int`; M136-2; M136-E2 |
| Step 3: `{**table, "holidays": hol}`, never assign (addition C) | Files 1 L166; T-noleak with whole-value equality (C1); M136-4 |
| Step 3: except tuple and message unchanged | Files 1; every step-4 leg asserts the exact line |
| Step 3: `_check` docstring | Files 1 (03 text, plus "the cached table is never altered", pinned by T-noleak) |
| Step 3 Feasibility: 29/29 holidays and 2/2 covers parse | `test_twelve_recaps_none_absent` (unchanged, now on parsed dates) and the T-noleak run, both exit 0 |
| Step 4: the 7 legs from 03 | Files 2, `test_holidays_table_bad_not_checked` (03's 7 legs plus 3 more, C2) |
| Step 4: T-noleak | Files 2, `test_holidays_cache_not_altered` (strengthened, C1) |
| Step 5: T-none-due | Files 2, `test_span_none_due` |
| Step 6: mutants M136-1..5, E1, E2 | Tests and checks 3 (plus M136-6, M136-7 from C3) |
| Step 7: 05 scope notes (`scan_calendar` raw strings; `holidays: []` accepted) | I2 writes both lines in 05; I3 checks them |
| (D) 27-date sweep as the feasibility count | T-sweep |
| Not adopted: `fromisoformat(x).isoformat() == x` round-trip check | DROPPED: pandas receives the parsed date, so no silent outcome remains; 0 of 29 and 0 of 2 real entries use another form (03 rows 48-49) |
| Not adopted: refusing `"holidays": []` | DROPPED: residual, guarded by `test_holiday_table_matches_nyse` (`len == 29`); named in 05 (step 7) |
| Not adopted: `scan_calendar` change | DROPPED: out of scope (R2 AGAINST 1); named in 05 |
| Not adopted: new `unreadable` wording | DROPPED: the request fixes the text |
| Missing inputs table, each row | See Guardrail tests, Missing inputs |
| Removed claim, row 15 | DROPPED: no plan line; pandas never sees such strings |

## Guardrail tests
- Feasibility:
  - span first date is a trading day, 27 of 27 starts with 8 moved → `test_span_sweep_november_2026` (`moved == 8`, every first date a weekday and not a holiday);
  - real table passes validation, 29/29 and 2/2 → `test_twelve_recaps_none_absent` plus `test_holidays_cache_not_altered` (exit 0 on the real table).
- Missing inputs:
  - config/holidays.json missing or bad JSON → existing `test_holidays_unreadable_not_checked[oserror, json]`;
  - `covers` key absent → `[no-covers-key]` (C2);
  - `covers` item not a str → `[covers-int]`;
  - `covers` count ≠ 2 → `[covers-3]`, `[covers-1]` (C2);
  - `holidays` key absent → `[no-holidays-key]`;
  - `holidays` not a list → `[holidays-str]`, `[holidays-empty-str]`, `[holidays-null]` (C2);
  - `holidays` item not a str or malformed → `[holiday-int]`, `[holiday-month-13]`;
  - `holidays` = `[]` → not refused, named residual (05), pinned elsewhere by `test_holiday_table_matches_nyse`;
  - no expected day → `test_span_none_due`;
  - recap files, git and tz → existing tests (`test_no_dated_file_not_checked`, `test_git_failure_not_checked`, `test_covers_tz_missing_not_checked`), unchanged.
- Compound checks:
  - scripts/recap_check.py::_check [the built try-block lines] and scripts/recap_check.py::report_lines [the built span line] → I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py <file> <function> --lines A-B` and of the same command with `--check work/136/05-build-report.md`.
  - Expected keys are a `not` drop (M136-6) and an IfExp `test` negate (M136-7). I2 takes the actual keys from the printed output and gives one row per key, with the first cell = the key.
  - NOT LISTED kinds with n > 0. Calls (`load_holidays`, `fromisoformat`, `isinstance`, `TypeError`) are covered by hand rows M136-2, M136-3 and M136-5. Subscripts (`table["covers"]`, `table["holidays"]`) get "none: a key change raises KeyError, pinned by `no-covers-key` / `no-holidays-key`". Any other kind with n > 0 gets a hand row or "none: <reason>".
- Info rows: none (no probe info row; every expected output is a whole-output assert).
- Guard flags: none (no flag tuple is added or touched).
- Mutant ids: M136-1, M136-2, M136-3, M136-4, M136-5, M136-6, M136-7; EQUIVALENT M136-E1, M136-E2.

Recurring issues checked (item 013):
- RI-001 (ESCALATED): both filters have computed counts in 03's Feasibility column, each pinned by a test above. The empty case (`none due`) is pinned.
- RI-014 (OPEN): no git-reading code changes, and every new test fakes `_git`.
- RI-016 (OPEN): mutants go through scripts/mutants.py with a BASE row, the same ids and a sha256 check.
- RI-017 (OPEN): this file has no HTML comment.
- GUARDED, also checked:
  - RI-002: no value is filled. The `""`/`null` → zero-holidays silent pass is closed. The cache-leak silent path in tickers.py L74 is pinned by T-noleak.
  - RI-003: parent item.
  - RI-004/005: the expected lines are 03 S1/S3/S4, re-derived there. I2 measures them, and a mismatch is a Deviation.
  - RI-006: no typed mutant total.
  - RI-007: FULL, I1-I3.
  - RI-008: py_compile on 3.11. Every leg raises the same type on 3.10 and 3.11+.
  - RI-010: every new line has a named test.
  - RI-012: only whole-output asserts.
  - RI-015: env line.
- Not applicable: RI-009, RI-011, RI-013.

## Expected result
- tests/test_recap_check.py gains 4 span tests, 10 bad-table legs and 1 no-leak test, and all pass. Every existing test passes unchanged, and the full suite has no new failure.
- The whole outputs are exactly 03 S1 (6 lines), S3 (4 lines) and S4 (3 lines). Each bad-table leg prints the single `RECAP: not checked (config/holidays.json unreadable (<Name>))` line with exit 1 and no traceback.
- M136-1..7 are each KILLED by the ids named above, and E1 and E2 are listed as EQUIVALENT with their reasons.
- The real recap output is unchanged today, because the earliest real file, 2026-11-11, is a trading day.
- No file outside scripts/recap_check.py and tests/test_recap_check.py changes (05/06 are step files).

Log fields: FIT WITH CHANGES | 2 files planned
