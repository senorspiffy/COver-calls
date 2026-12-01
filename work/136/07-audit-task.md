# 07 Audit task - 136
I3 PASS (round 1) at head 34eaf15 (build 64c0946, 05 and the I2 log line in 34eaf15), on daily-fixes/2026-11-30 (rules branch). Two files changed outside work/ and logs/: scripts/recap_check.py (+11/-6) and tests/test_recap_check.py (+116). No file under ccbot/, config/, data/, templates/ or .claude changed. Things to look at:
1. **Span rule.** `report_lines` now prints `exp[0]..exp[-1]`. Check that T-sweep (27 starts, `moved == 8`), T-weekend (03 S1), T-holiday-first (03 S3) and T-none-due (03 S4) pin it, and that the real output for `origin/claude/project-thread-f64g3k` is unchanged. 06 shows base 15b9a50 and head 34eaf15 byte-identical at `--now 2026-12-01T12:00:00+00:00`.
2. **`_check` validation.** The try block does a covers 2-item unpack, then the `isinstance(list)` check, then the parse of every holiday. The parsed list goes to `recap_status` through `{**table, "holidays": hol}`, and nothing is assigned into the cached table. Check that the 10 `test_holidays_table_bad_not_checked` legs give each Name in 04's table, and that T-noleak compares the whole cached value with the file.
3. **Mutants.**
   - I3's runner at 34eaf15e7e14 (BASE 44 ids) ran 15 rows. The 9 rows from 04 match I2's runner at 64c0946: M136-1..7 KILLED, and E1/E2 SURVIVED as EQUIVALENT.
   - I3 added I3-a, b, c and f, all KILLED, and I3-d and I3-e (parse `[1:]` / `[:-1]`), both SURVIVED.
   - Re-run one or two rows with scripts/mutants.py at a commit holding build and 05.
   - Decide whether the I3-d/I3-e survivors (no leg corrupts the first or last holiday entry) justify a follow-up item.
4. **05 Deviation 1.** M136-3 does not fail `[holidays-null]`, because `None` raises TypeError in the same try through the comprehension. 06 confirmed this. The null leg still pins the null case.
5. **Residuals (05 scope notes).** `"holidays": []` is accepted (guarded elsewhere by `test_holiday_table_matches_nyse`). `scan_calendar` still passes raw strings. `early_closes` is not validated by `_check`, and `recap_status` does not read it. `covers` with lo > hi is not refused (unchanged from 129). Decide whether any of these needs an item.
6. **Branch-level red suite (not this item).** `test_repo_pipeline_has_no_skipped_items` fails at head on the pre-existing `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083` and `UNTRACKED CHANGE: ab4effa` lines. Head suite: 1 failed, 1614 passed, 1 skipped (= 05's base 1599 + 15).
7. **python3.10** is not on PATH in this container. RI-008 coverage rests on python3.11 py_compile (exit 0) and 03 row 12's CPython sources.
A1 result: PASS (2026-12-01, logs/audit/2026-12-01-136.md)
