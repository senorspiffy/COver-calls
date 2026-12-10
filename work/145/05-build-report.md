# 05 Build report - 145
Scratch dir: /home/claude/scratch/i2-145-r1-_33qau30

Round 1, I2, branch daily-fixes/2026-12-09, build started from fd7b0fb (Item 143 I3 log commit). 04 says the build order is 143, 144, then 145; 144 is not built yet on this branch (its last log line is I1). 04's branch-fit check found no file shared with 143 or 144 (`recap_check` 0 hits in work/143, work/144), and the orchestrator asked for 145 now, so the "after 144" ids in Tests step 1 are the ids at fd7b0fb (test_recap_check.py is not touched by 143 or 144).

## Changes made (file: what changed)
- `scripts/recap_check.py`:
  - New module helper `_invalid(what)` after `class NotChecked`, returning `NotChecked(f"config/holidays.json invalid ({what})")`, with the docstring from 04 Files 1.
  - `_check` try block replaced by 04 Files 1's code, in its order and shape (c0 to c7). The `_lo, _hi` names are now `lo, hi`. The except tuple `(OSError, ValueError, KeyError, TypeError)` and its `unreadable (<Name>)` text are unchanged; NotChecked is not in it. Nothing is assigned into `table`; the `recap_status(files, now, {**table, "holidays": hol}, tz)` line is unchanged.
  - `_check` docstring gains 03 step 1's sentence word for word (wrapped over 3 lines at the file's width). Module docstring unchanged.
- `tests/test_recap_check.py`:
  - `_bad_table`: 22 legs added to the elif chain, each on the fresh `json.loads` copy (table-list, table-empty-dict, holiday-first-month-13, holiday-last-month-13, holidays-dict, holidays-empty-list, covers-dict, covers-reversed, covers-one-day, covers-hi-last-holiday, holiday-after-covers, no-2026/no-2027/no-2028 in one branch, partial-2028, partial-2026, early-closes-str, early-close-month-13, early-close-int, early-close-holiday, no-early-closes-key).
  - `BAD_LEGS`: the 7 legs of 03 step 3a appended after the 10 old tuples (old tuples byte-equal).
  - New `INV`, `INVALID_LEGS` (14 legs: 03 S5's 13 plus I1's partial-2026) and `test_holidays_table_invalid_not_checked`.
  - New `PINNED` message, helper `_trading_days` (used by T-yearend to build its 9 files), `test_year_end_span`, `test_first_holiday_is_extra`, `test_last_holiday_not_due` (each with the precondition assert and the PINNED message), and `test_shipped_table_passes_145_checks` (C3).
- Scope notes (03 step 7):
  - ccbot/bot.py L271 still reads `early_closes` as raw strings and is unchanged (follow-up candidate in 04 Expected result).
  - `scan_calendar` is unchanged.
  - R1 (E), the 2027 year-end fixture, is not built (no mutant needs it).

## Connectivity check
- [x] every new function/rule is used: `_invalid` is called by all 8 new refusals in `_check`; `_check` is called by `main`. In the tests, `_trading_days` is called by `test_year_end_span`; `INV` builds the `INVALID_LEGS` lines; `PINNED` is used by the 3 precondition asserts; every new `_bad_table` leg is named in `BAD_LEGS` or `INVALID_LEGS` (22 legs = 7 + 14 + 1 branch shared by no-2026/2027/2028; the 14 INVALID ids and 7 BAD ids are in the collected id diff below).
- [x] every input has a source, every output has a consumer: input config/holidays.json via `expiries.load_holidays` (read only). Each new refusal is a NotChecked whose text `main` prints as `RECAP: not checked (...)` with exit 1; the A1 daily audit pastes that output (A1_RECAP, TPL_NOTE, unchanged).
- [x] every branch ends in a defined result: c0-c7 each raise NotChecked with a named reason; a missing `early_closes` key or a bad entry raises KeyError/ValueError/TypeError inside the try, giving `unreadable (<Name>)`; a valid table runs as before (real run byte-equal below). A partially covered year is not counted (partial-2028, partial-2026 legs pin the result).
- [x] no leftover TODOs or unused files: `grep -n "TODO\|FIXME"` over both files prints nothing (exit 1). No new file outside work/145.
- Missing-data policy: no value is defaulted; an empty, wrong-type or overlapping table is a named exit-1 line, never a pass.
  - `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`: 38 lines, exit 0, all pre-existing: `git diff -- ccbot/ config/` is empty (0 lines), so no hit is new or changed.
  - The same grep over the two changed files prints 2 lines, both pre-existing and unchanged by this diff: scripts/recap_check.py L55 (`rest is not None and "/" not in rest`, parse_listing) and L153 (`now.tzinfo is not None and now.utcoffset() is not None`, _parse_now). No hit in tests/test_recap_check.py (an early draft's `.get(d.year, 0)` counter in the C3 test was replaced with a set comprehension before the build commit).
  - Numeric dataclass defaults (014): no dataclass in the diff. `>`/`<` with NaN (014): every new comparison is between `datetime.date` values or ints from `date.year`; no float, so no NaN side.
- Feasibility (04 Guardrail tests, 03 S6, measured on the build): `test_shipped_table_passes_145_checks` passes on the shipped config/holidays.json: covers a 2-item list, lo < hi, per-year counts `{2026: 10, 2027: 10, 2028: 9}`, 29 of 29 holidays inside covers, 5 early closes parse, 0 of 5 are holidays; TWELVE exits 0. `test_twelve_recaps_none_absent` passes (0 refusals). Fixture windows: T-yearend 9 files (`assert len(files) == 9`) and expected 9; T-first-holiday expected 1; T-last-holiday expected 2, each pinned by its whole-output assert (all pass).

## Test output (pasted, not summarized)
04 Tests step 1, before the edit (at fd7b0fb, working tree clean apart from work/143/04-build-plan.md, which another agent is editing):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b python3 -m pytest -q --collect-only -p no:cacheprovider tests/test_recap_check.py | tail -1
44 tests collected in 0.99s
```
The 44 ids are saved in /home/claude/scratch/i2-145-r1-_33qau30/ids-before.txt.

04 Tests step 2, after the edit:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b python3 -m pytest -q -p no:cacheprovider tests/test_recap_check.py
.....................................................................    [100%]
69 passed in 6.81s
$ diff ids-before.txt ids-after.txt   (collected ids, same command as step 1)
43a44,68
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[holiday-first-month-13]
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[holiday-last-month-13]
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[holidays-dict]
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[table-empty-dict]
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[early-close-month-13]
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[early-close-int]
> tests/test_recap_check.py::test_holidays_table_bad_not_checked[no-early-closes-key]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[table-list]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[covers-dict]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[covers-reversed]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[covers-one-day]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[holidays-empty-list]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[holiday-after-covers]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[no-2026]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[no-2027]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[no-2028]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[partial-2028]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[partial-2026]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[early-closes-str]
> tests/test_recap_check.py::test_holidays_table_invalid_not_checked[early-close-holiday]
> tests/test_recap_check.py::test_year_end_span
> tests/test_recap_check.py::test_first_holiday_is_extra
> tests/test_recap_check.py::test_last_holiday_not_due
> tests/test_recap_check.py::test_shipped_table_passes_145_checks
```
The diff only adds lines after the 43rd old id (the 44th old id, `test_holidays_cache_not_altered`, follows the new block in the file, so `diff` shows it as kept): every old id is unchanged and the new ids are exactly 04 Files 2's.

04 Tests step 4 (RI-008), builtin `compile()` on Python 3.11 (`py_compile` writes a `.pyc`, so not used):
```
$ for f in scripts/recap_check.py tests/test_recap_check.py; do PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b python3.11 -c "import sys; compile(open(sys.argv[1],'rb').read(), sys.argv[1], 'exec', dont_inherit=True); print('compiled', sys.argv[1])" $f; done
compiled scripts/recap_check.py
compiled tests/test_recap_check.py
```

04 Tests step 5, real run on the recap ref, before (fd7b0fb) and after (build) with the same fixed `--now 2026-12-10T00:14:05+00:00` (taken from `date -u` once and reused, so the two runs differ only by the code):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-12-10T00:14:05+00:00 > real-before.txt   (before the edit)
exit 0
$ (same command after the edit) > real-after.txt
exit 0
$ cmp real-before.txt real-after.txt; echo "cmp exit $?"
cmp exit 0
$ cat real-after.txt
RECAP: origin/claude/project-thread-f64g3k @f936894: expected 19 (2026-11-11..2026-12-08), present 19, absent 0
RECAP ABSENT: none
RECAP NOT YET DUE: 2026-12-09 (Wed), due 2026-12-10 10:30 UTC, no file yet
```
