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

04 Guardrail tests, Compound checks: the build's try block is `try:` at scripts/recap_check.py L165 through `except (OSError, ValueError, KeyError, TypeError) as e:` at L193 (read from the build with `grep -n`). Listing at f001259:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-__oogm4b python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 165-193
_check/not@+11.1:drop not isinstance(table, dict)
_check/not@+13.1:drop not isinstance(table["covers"], list)
_check/cmp@+16.1:ge lo > hi
_check/cmp@+16.1:le lo > hi
_check/not@+18.1:drop not isinstance(table["holidays"], list)
_check/not@+21.1:drop not hol
_check/not@+24.1:drop not lo <= d <= hi
_check/cmp@+24.1:lt lo <= d <= hi
_check/cmp@+24.1:gt lo <= d <= hi
_check/cmp@+24.2:lt lo <= d <= hi
_check/cmp@+24.2:gt lo <= d <= hi
_check/and@+27.1:swap lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol)
_check/opnd@+27.1:drop lo <= date(y, 1, 1)
_check/cmp@+27.1:lt lo <= date(y, 1, 1)
_check/cmp@+27.1:gt lo <= date(y, 1, 1)
_check/opnd@+27.2:drop date(y, 12, 31) <= hi
_check/cmp@+27.2:lt date(y, 12, 31) <= hi
_check/cmp@+27.2:gt date(y, 12, 31) <= hi
_check/opnd@+27.3:drop not any(d.year == y for d in hol)
_check/not@+27.1:drop not any(d.year == y for d in hol)
_check/cmp@+27.3:ne d.year == y
_check/cmp@+27.3:le d.year == y
_check/cmp@+27.3:ge d.year == y
_check/not@+30.1:drop not isinstance(ec, list)
_check/cmp@+35.1:not-in e in holiday_set
NOT LISTED other-call 28
NOT LISTED subscript 5
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 25
exit 0
```

NOT LISTED kinds with n > 0 in that window:
- other-call 28: none: covered by the removal rows M145-1..15 and the unreadable legs (04's words). Checked against the build: the calls are `load_holidays`, 5 `isinstance`, 8 `_invalid`, 3 `date.fromisoformat`, the `.isoformat()` calls inside the reason f-strings (each reason line is asserted whole by an INVALID_LEGS id), `range`, 2 `date(...)`, `any` and `set`. One has no killer and is equivalent: `set(hol)` -> `hol` gives the same `in` result on a list of dates (membership only; set is for speed).
- subscript 5 (`table["covers"]` x2, `table["holidays"]` x2, `table["early_closes"]`): none: covered by the KeyError legs no-covers-key, no-holidays-key, no-early-closes-key, table-empty-dict (04's words: unreadable legs).
- binop 1 (`hi.year + 1`): hand row h-range, KILLED.
- int-constant 5: the `1` of `hi.year + 1` is h-range; the 4 date constants of c5 got hand rows h-c1 to h-c4 (not named in 04; added under 04's "Each NOT LISTED kind with n > 0 gets hand rows or `none: <reason>`"). All 4 SURVIVED: see Deviations, Finding F-1.

Mutants (04 Guardrail tests, Mutant ids). Run at the build commit f001259 (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (unchanged since f001259: `git status --porcelain` lists only work/143/04-build-plan.md, another agent's file, and each run's CLEAN line says `0 lines`). Rows: one per printed conjuncts key (25, ids k01-k25, first cell = the key), the 04 plan ids I3-d, I3-e, a5, a6, M-lo, M145-1..15 (20; M145-4/7/8/10/11 repeat k03/k10/k08/k14/k17 as their own rows), h-range, and h-c1 to h-c4. Rows files /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-NN.json and cell file /home/claude/scratch/i2-145-r1-_33qau30/gen/meta.json, written by `python3 -B /home/claude/scratch/i2-145-r1-_33qau30/gen/gen_rows.py /home/claude/cover-calls f001259 /home/claude/scratch/i2-145-r1-_33qau30/gen`, which exits 1 unless each anchor occurs exactly once in scripts/recap_check.py at f001259, differs from its replacement and the mutated file compiles with the builtin `compile()` (it printed `rows 50 chunks 13`, exit 0). The worker restarts commands over about 10 minutes, so the rows ran as 13 runner runs of at most 4 rows, one per command, each with its own BASE and its own `Mutant base:` / `Mutant rows:` pair and table. Selection: `--paths tests/test_recap_check.py` (the whole file, 69 ids). Tables are made from the runner output by /home/claude/scratch/i2-145-r1-_33qau30/gen/mktable.py, which also checks that each row's 04 killer is in its failed set (it printed `CHECK killer in failed set: 44 yes, 2 no`; the 2 are k15 and k18, see Deviation 2; the 4 h-c rows have no planned killer). Result: 46 KILLED, 4 SURVIVED (h-c1 to h-c4), 0 ERROR, 0 EQUIVALENT.

Item-107 check line for the runner commands (the runner also prints its own child `ENV True <prefix>` lines in each fence):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki
```

Run 01 (00:22:25 to 00:22:46 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-01.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i2-145-r1-_33qau30/mut
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp9_ulp_n8/pyc-base-zv4m3hft
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k01 KILLED | 58 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp9_ulp_n8/pyc-0-abr642vd
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-1]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-3]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-first-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-last-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-dict]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-null]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-covers-key]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-holidays-key]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[table-empty-dict]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-dict]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-reversed]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[table-list]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k02 KILLED | 55 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp9_ulp_n8/pyc-1-g5cx82_x
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-1]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-3]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-first-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-last-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-dict]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-null]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-holidays-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-dict]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-reversed]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k03 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp9_ulp_n8/pyc-2-z11r_v8a
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
k04 KILLED | 51 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp9_ulp_n8/pyc-3-jnuo6eaf
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-first-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-last-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-dict]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-null]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-holidays-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-reversed]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/not@+11.1:drop | k01 | c0 `not isinstance(table, dict)` -> `isinstance(...)` | KILLED | 58 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/not@+13.1:drop | k02 | c1 `not isinstance(covers, list)` -> `isinstance(...)` | KILLED | 55 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/cmp@+16.1:ge | k03 | c2 `lo > hi` -> `lo >= hi` | KILLED | test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-one-day] |
| _check/cmp@+16.1:le | k04 | c2 `lo > hi` -> `lo <= hi` | KILLED | 51 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |

Run 02 (00:22:53 to 00:23:07 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-02.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmplax35i97/pyc-base-azak95sx
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k05 KILLED | 46 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmplax35i97/pyc-0-dvparn7i
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-first-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-last-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-dict]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k06 KILLED | 41 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmplax35i97/pyc-1-0q4ejpfk
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k07 KILLED | 40 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmplax35i97/pyc-2-xhlnku2e
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k08 KILLED | 38 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmplax35i97/pyc-3-4f22sxwi
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/not@+18.1:drop | k05 | `not isinstance(holidays, list)` -> `isinstance(...)` | KILLED | 46 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/not@+21.1:drop | k06 | c3 `not hol` -> `hol` | KILLED | 41 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/not@+24.1:drop | k07 | c4 `not lo <= d <= hi` -> `lo <= d <= hi` | KILLED | 40 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/cmp@+24.1:lt | k08 | c4 `lo <= d` -> `lo < d` | KILLED | 38 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |

Run 03 (00:23:12 to 00:23:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-03.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpizl7aehn/pyc-base-590y_zu_
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k09 KILLED | 40 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpizl7aehn/pyc-0-nb9fvlr8
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k10 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpizl7aehn/pyc-1-shyrm_qs
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
k11 KILLED | 40 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpizl7aehn/pyc-2-aaymbkef
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k12 KILLED | 37 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpizl7aehn/pyc-3-p7iijcsw
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+24.1:gt | k09 | c4 `lo <= d` -> `lo > d` | KILLED | 40 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/cmp@+24.2:lt | k10 | c4 `d <= hi` -> `d < hi` | KILLED | test_holidays_table_invalid_not_checked[covers-hi-last-holiday], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-hi-last-holiday] |
| _check/cmp@+24.2:gt | k11 | c4 `d <= hi` -> `d > hi` | KILLED | 40 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/and@+27.1:swap | k12 | c5 `and ... and` -> `or ... or` | KILLED | 37 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |

Run 04 (00:23:25 to 00:23:37 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-04.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpkur29u70/pyc-base-neem151b
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k13 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpkur29u70/pyc-0-5nwwk6md
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
k14 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpkur29u70/pyc-1-bwln6rtf
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
k15 KILLED | 4 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpkur29u70/pyc-2-5kj_lvb1
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
k16 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpkur29u70/pyc-3-c0jzj6sk
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/opnd@+27.1:drop | k13 | c5 drop `lo <= date(y, 1, 1)` | KILLED | test_holidays_table_invalid_not_checked[partial-2026] | yes: test_holidays_table_invalid_not_checked[partial-2026] |
| _check/cmp@+27.1:lt | k14 | c5 `lo <= date(y, 1, 1)` -> `<` | KILLED | test_holidays_table_invalid_not_checked[no-2026] | yes: test_holidays_table_invalid_not_checked[no-2026] |
| _check/cmp@+27.1:gt | k15 | c5 `lo <= date(y, 1, 1)` -> `>` | KILLED | 4 ids, first test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027] | NO: test_twelve_recaps_none_absent |
| _check/opnd@+27.2:drop | k16 | c5 drop `date(y, 12, 31) <= hi` | KILLED | test_holidays_table_invalid_not_checked[partial-2028] | yes: test_holidays_table_invalid_not_checked[partial-2028] |

Run 05 (00:23:38 to 00:23:50 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-05.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp8jwj9j5s/pyc-base-uldnzszw
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k17 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp8jwj9j5s/pyc-0-jhb7rjda
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k18 KILLED | 4 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp8jwj9j5s/pyc-1-vckxywbi
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k19 KILLED | 37 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp8jwj9j5s/pyc-2-clwg82qb
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
k20 KILLED | 38 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmp8jwj9j5s/pyc-3-5c9cw1k2
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+27.2:lt | k17 | c5 `date(y, 12, 31) <= hi` -> `<` | KILLED | test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2028] |
| _check/cmp@+27.2:gt | k18 | c5 `date(y, 12, 31) <= hi` -> `>` | KILLED | 4 ids, first test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027] | NO: test_twelve_recaps_none_absent |
| _check/opnd@+27.3:drop | k19 | c5 drop `not any(...)` | KILLED | 37 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| _check/not@+27.1:drop | k20 | c5 `not any(...)` -> `any(...)` | KILLED | 38 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |

Run 06 (00:23:50 to 00:24:03 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-06.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpup73q7q_/pyc-base-vm92_w8s
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k21 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpup73q7q_/pyc-0-vfwn76z6
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k22 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpup73q7q_/pyc-1-hwbion9r
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k23 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpup73q7q_/pyc-2-s9nuk6dg
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
RESTORED scripts/recap_check.py sha256 5111450d674d
k24 KILLED | 35 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpup73q7q_/pyc-3-earfd0wl
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+27.3:ne | k21 | c5 `d.year == y` -> `!=` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2027] |
| _check/cmp@+27.3:le | k22 | c5 `d.year == y` -> `<=` | KILLED | test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2027] |
| _check/cmp@+27.3:ge | k23 | c5 `d.year == y` -> `>=` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027] | yes: test_holidays_table_invalid_not_checked[no-2027] |
| _check/not@+30.1:drop | k24 | c6 `not isinstance(ec, list)` -> `isinstance(...)` | KILLED | 35 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |

Run 07 (00:24:03 to 00:24:16 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-07.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfiftdvo7/pyc-base-9dhw8tp5
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
k25 KILLED | 32 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfiftdvo7/pyc-0-_bggub8k
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
I3-d KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfiftdvo7/pyc-1-lffzhpi5
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-first-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
I3-e KILLED | 4 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfiftdvo7/pyc-2-i0kh0lp1
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-last-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_last_holiday_not_due
RESTORED scripts/recap_check.py sha256 5111450d674d
a5 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfiftdvo7/pyc-3-cct6t_6t
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+35.1:not-in | k25 | c7 `e in holiday_set` -> `not in` | KILLED | 32 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| I3-d | I3-d | `table["holidays"]` -> `[1:]` in the parse | KILLED | test_first_holiday_is_extra, test_holidays_table_bad_not_checked[holiday-first-month-13], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_first_holiday_is_extra |
| I3-e | I3-e | `table["holidays"]` -> `[:-1]` in the parse | KILLED | 4 ids, first test_holidays_table_bad_not_checked[holiday-last-month-13], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_last_holiday_not_due |
| a5 | a5 | recap_status gets only `h.month == 11` holidays | KILLED | test_first_holiday_is_extra, test_last_holiday_not_due, test_year_end_span | yes: test_year_end_span |

Run 08 (00:24:22 to 00:24:34 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-08.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpnozyx69a/pyc-base-9bkvvn7t
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
a6 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpnozyx69a/pyc-0-9pd39pkh
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-dict]
RESTORED scripts/recap_check.py sha256 5111450d674d
M-lo KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpnozyx69a/pyc-1-6xmzohyg
    FAILED tests.test_recap_check::test_first_holiday_is_extra
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-1 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpnozyx69a/pyc-2-ixzf4qj_
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[table-list]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-2 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpnozyx69a/pyc-3-9aa607xr
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-dict]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| a6 | a6 | holidays list check accepts `(list, dict)` | KILLED | test_holidays_table_bad_not_checked[holidays-dict] | yes: test_holidays_table_bad_not_checked[holidays-dict] |
| M-lo | M-lo | recap_status `start < lo` -> `start <= lo` | KILLED | test_first_holiday_is_extra | yes: test_first_holiday_is_extra |
| M145-1 | M145-1 | c0 removed | KILLED | test_holidays_table_invalid_not_checked[table-list] | yes: test_holidays_table_invalid_not_checked[table-list] |
| M145-2 | M145-2 | c1 removed | KILLED | test_holidays_table_invalid_not_checked[covers-dict] | yes: test_holidays_table_invalid_not_checked[covers-dict] |

Run 09 (00:24:34 to 00:24:47 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-09.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpk9q1o2km/pyc-base-rzr761y7
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
M145-3 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpk9q1o2km/pyc-0-s9rbnmdw
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-reversed]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-4 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpk9q1o2km/pyc-1-y9w7tzuv
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-5 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpk9q1o2km/pyc-2-dzc2rlvd
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-6 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpk9q1o2km/pyc-3-_6g55615
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-3 | M145-3 | c2 removed | KILLED | test_holidays_table_invalid_not_checked[covers-reversed] | yes: test_holidays_table_invalid_not_checked[covers-reversed] |
| M145-4 | M145-4 | c2 `>` -> `>=` | KILLED | test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-one-day] |
| M145-5 | M145-5 | c3 removed | KILLED | test_holidays_table_invalid_not_checked[holidays-empty-list] | yes: test_holidays_table_invalid_not_checked[holidays-empty-list] |
| M145-6 | M145-6 | c4 removed | KILLED | test_holidays_table_invalid_not_checked[holiday-after-covers] | yes: test_holidays_table_invalid_not_checked[holiday-after-covers] |

Run 10 (00:24:47 to 00:25:00 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-10.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpm2s9my01/pyc-base-761psa2s
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
M145-7 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpm2s9my01/pyc-0-xmugisub
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-8 KILLED | 38 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpm2s9my01/pyc-1-nyflxnv8
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[no-early-closes-key]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_shipped_table_passes_145_checks
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-9 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpm2s9my01/pyc-2-rzwttp5o
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-10 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpm2s9my01/pyc-3-rhghkatw
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-7 | M145-7 | c4 `d <= hi` -> `d < hi` | KILLED | test_holidays_table_invalid_not_checked[covers-hi-last-holiday], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-hi-last-holiday] |
| M145-8 | M145-8 | c4 `lo <= d` -> `lo < d` | KILLED | 38 ids, first test_covers_edges_and_tz[now-0459], test_covers_edges_and_tz[now-0500] | yes: test_twelve_recaps_none_absent |
| M145-9 | M145-9 | c5 removed | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2027] |
| M145-10 | M145-10 | c5 `lo <= date(y, 1, 1)` -> `<` | KILLED | test_holidays_table_invalid_not_checked[no-2026] | yes: test_holidays_table_invalid_not_checked[no-2026] |

Run 11 (00:25:00 to 00:25:14 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-11.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfqtsivjc/pyc-base-i2_6lmiw
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
M145-11 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfqtsivjc/pyc-0-1oxx5br3
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-12 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfqtsivjc/pyc-1-jjw6qlxk
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-13 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfqtsivjc/pyc-2-2hjl1k9n
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-14 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmpfqtsivjc/pyc-3-lf_kimwh
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-11 | M145-11 | c5 `date(y, 12, 31) <= hi` -> `<` | KILLED | test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2028] |
| M145-12 | M145-12 | c5 counts every year in the range | KILLED | test_holidays_table_invalid_not_checked[partial-2026], test_holidays_table_invalid_not_checked[partial-2028] | yes: test_holidays_table_invalid_not_checked[partial-2028] |
| M145-13 | M145-13 | c6 removed | KILLED | test_holidays_table_invalid_not_checked[early-closes-str] | yes: test_holidays_table_invalid_not_checked[early-closes-str] |
| M145-14 | M145-14 | early_closes parse removed (c7 compares raw strings) | KILLED | test_holidays_table_bad_not_checked[early-close-int], test_holidays_table_bad_not_checked[early-close-month-13], test_holidays_table_invalid_not_checked[early-close-holiday] | yes: test_holidays_table_bad_not_checked[early-close-month-13] |

Run 12 (00:25:14 to 00:25:27 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-12.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmptvv5s988/pyc-base-tpagvtfr
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
M145-15 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmptvv5s988/pyc-0-0jjk7a0d
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
RESTORED scripts/recap_check.py sha256 5111450d674d
h-range KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmptvv5s988/pyc-1-7lnotman
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
h-c1 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmptvv5s988/pyc-2-v73hhawg
RESTORED scripts/recap_check.py sha256 5111450d674d
h-c2 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmptvv5s988/pyc-3-3weifvlh
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-15 | M145-15 | c7 removed | KILLED | test_holidays_table_invalid_not_checked[early-close-holiday] | yes: test_holidays_table_invalid_not_checked[early-close-holiday] |
| h-range | h-range | c5 `range(lo.year, hi.year + 1)` -> `range(lo.year, hi.year)` | KILLED | test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2028] |
| h-c1 | h-c1 | int constant: c5 `date(y, 1, 1)` -> `date(y, 1, 2)` | SURVIVED | none | none planned (hand row) |
| h-c2 | h-c2 | int constant: c5 `date(y, 1, 1)` -> `date(y, 2, 1)` | SURVIVED | none | none planned (hand row) |

Run 13 (00:25:27 to 00:25:34 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/mutants.py --ref f001259 --rows /home/claude/scratch/i2-145-r1-_33qau30/gen/chunk-13.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i2-145-r1-_33qau30/mut --timeout 300` (the last `exit` line was appended by the shell):
```
REF f001259 = f00125962c76de7695bfba9a6b7783fba2c388b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == f00125962c76:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == f00125962c76:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == f00125962c76:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == f00125962c76:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmppho5agcr/pyc-base-0g240i78
BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped
h-c3 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmppho5agcr/pyc-0-xry6ewif
RESTORED scripts/recap_check.py sha256 5111450d674d
h-c4 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i2-145-r1-_33qau30/mut/tmppho5agcr/pyc-1-q5vxrdpl
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 2
exit 0
```

Mutant base: 69 ids at f00125962c76
Mutant rows: 2

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| h-c3 | h-c3 | int constant: c5 `date(y, 12, 31)` -> `date(y, 12, 30)` | SURVIVED | none | none planned (hand row) |
| h-c4 | h-c4 | int constant: c5 `date(y, 12, 31)` -> `date(y, 11, 30)` | SURVIVED | none | none planned (hand row) |

`scripts/conjuncts.py --check` on this 05 (item 125), run after the tables above were written:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-_5pu29ki python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 165-193 --check work/145/05-build-report.md
_check/not@+11.1:drop not isinstance(table, dict)
_check/not@+13.1:drop not isinstance(table["covers"], list)
_check/cmp@+16.1:ge lo > hi
_check/cmp@+16.1:le lo > hi
_check/not@+18.1:drop not isinstance(table["holidays"], list)
_check/not@+21.1:drop not hol
_check/not@+24.1:drop not lo <= d <= hi
_check/cmp@+24.1:lt lo <= d <= hi
_check/cmp@+24.1:gt lo <= d <= hi
_check/cmp@+24.2:lt lo <= d <= hi
_check/cmp@+24.2:gt lo <= d <= hi
_check/and@+27.1:swap lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol)
_check/opnd@+27.1:drop lo <= date(y, 1, 1)
_check/cmp@+27.1:lt lo <= date(y, 1, 1)
_check/cmp@+27.1:gt lo <= date(y, 1, 1)
_check/opnd@+27.2:drop date(y, 12, 31) <= hi
_check/cmp@+27.2:lt date(y, 12, 31) <= hi
_check/cmp@+27.2:gt date(y, 12, 31) <= hi
_check/opnd@+27.3:drop not any(d.year == y for d in hol)
_check/not@+27.1:drop not any(d.year == y for d in hol)
_check/cmp@+27.3:ne d.year == y
_check/cmp@+27.3:le d.year == y
_check/cmp@+27.3:ge d.year == y
_check/not@+30.1:drop not isinstance(ec, list)
_check/cmp@+35.1:not-in e in holiday_set
NOT LISTED other-call 28
NOT LISTED subscript 5
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 25
CHECK 25 of 25 listed covered, 0 missing, 0 unknown
exit 0
```

04 Tests step 3, full suite from the repo root, after the mutant runs (build code at f001259; 05 then held everything above this paragraph):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i2-145-r1-_33qau30/pyc-7xffvplt python3 -m pytest -q
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1913 passed, 1 skipped in 303.05s (0:05:03)
```
(00:26:40 to 00:31:44 UTC, exit 1). An earlier full run at the same code, before 05 existed (00:15:18 to 00:20:16 UTC), printed `1 failed, 1913 passed, 1 skipped in 297.29s (0:04:57)` with the same failed id.

Suite: 1 failed, 1913 passed, 1 skipped in 303.05s (0:05:03)

The one failure is `test_repo_pipeline_has_no_skipped_items` (RI-018 known line; i2-builder step 3, items 071 and 143). Its failing lines, read from the whole `python3 scripts/check_pipeline.py` output, not from the first assert. Parent-commit clause: the build commit's first parent is `f001259^` = fd7b0fb0f33bf6014094fc26072e780eb23d03d2. `check_pipeline.py` run in a detached worktree of it (/home/claude/scratch/i2-145-r1-_33qau30/wt-parent, exit 1) and in this checkout after the mutant runs (exit 1); whole parent output saved in /home/claude/scratch/i2-145-r1-_33qau30/cp-parent.txt (172 lines). Diff of the two:
```
$ diff cp-parent.txt cp-now.txt
145c145
< 145: in progress (FULL: next 05)
---
> 145: in progress (FULL: next 06)
159c159
< INCOMPLETE: none
---
> INCOMPLETE: 145 (no log line for I2)
```
Failing lines in the current output, each judged:
```
STUCK: none
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 143
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 145 (no log line for I2)
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
UNTRACKED CHANGE: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
SKIPPED: none
```
- `I3 FAIL: 122, 143`: names items sent back (item 071), and identical at the parent: expected, not a defect of this build.
- `LOOP LIMIT: 122 (...)`: identical at the parent (item 143 clause): expected.
- `INCOMPLETE: 145 (no log line for I2)`: not covered (new line, this item's own entry). It clears when the I2 log line for 145 is committed (the next commit); I3's step 2 check_pipeline run shows whether it is gone. The test's own copy (suite output above) still listed the 'Mutant rows:' / 'Mutant base:' reasons because the committed 05 at that time (f001259) had no mutant section yet; the working-tree 05 has them now and `cp-now` no longer lists them.
- RULE NOT SEEN 083 and the LOG TIME / LOG BATCH not-checked notes are identical at the parent.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat fd7b0fb f001259`: scripts/recap_check.py, tests/test_recap_check.py, work/145/05-build-report.md; no ccbot/realtest.py, TRIGGER or TRIGGER_DIRS file; config/holidays.json is read only, `git diff -- ccbot/ config/` empty)

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
`RULES BRANCH:` in the current check_pipeline output: `none`.

1. Build order: 04 says 143, 144, then 145; 144 is not yet built on this branch (only its I1 line). Built on the orchestrator's instruction; no shared file (04 Branch fit), so the before-ids were taken at fd7b0fb.
2. Planned killers off for 2 rows (not survivors): 04 says the c5 `gt` cmp mutants are "killed by twelve". Measured: `lo > date(y, 1, 1)` (k15) and `date(y, 12, 31) > hi` (k18) make no shipped year count as full, so twelve passes; both are KILLED instead by the no-2026/no-2027/no-2028 legs plus partial-2028 (k15) or partial-2026 (k18), 4 ids each (tables above). No change made.
3. Hand rows h-c1 to h-c4 (int constants of c5) were added under 04's NOT LISTED rule; 04 named only h-range.
4. Finding F-1 (for I3 / I1, not fixed here: a new test leg is beyond the plan): h-c1 to h-c4 SURVIVED (0 failed of 69 each). They shift the full-year edges inward or outward (`date(y, 1, 2)`, `date(y, 2, 1)`, `date(y, 12, 30)`, `date(y, 11, 30)`). Every leg has covers lo on Jan 1 or far from it (Nov 26, Dec 26) and hi on Dec 31, Dec 25 or Jan 10, so no leg sits between the true edge and the shifted one. Example killer, not built: covers `["2026-01-02", "2028-12-31"]` with the 2026 entries dropped expects `holiday table covers 2026-01-02..2028-12-31; add NYSE dates for 2026` and would kill h-c1 (2026 counted full gives `invalid (no holiday in 2026)`); a covers hi of `2028-12-30` with the 2028 entries dropped would kill h-c3. The plan's own rows (I3-d, I3-e, a5, a6, M-lo, M145-1..15, h-range, every conjuncts key) are all KILLED.
5. `test_year_end_span` builds its 9 files with a small helper `_trading_days` and asserts `len(files) == 9` (03 S1's count) before running; 04 named the files only by range.

Recurring issues checked (item 013), each open or ESCALATED entry in logs/recurring-issues.md, against this build:
- RI-001 (ESCALATED): every new filter's count on the shipped file is measured by `test_shipped_table_passes_145_checks` (10/10/9, 29 of 29 inside, 0 of 5 overlap) and `test_twelve_recaps_none_absent` (0 refusals); every fixture window's candidate count is pinned by its whole-output assert. Finding F-1 shows the full-year edge is pinned only at equality, not one day inside.
- RI-014 (OPEN): `_git` unchanged; every new test fakes it with `_fake_git`; no clone-depth input.
- RI-017 (OPEN): no shared markdown log edited by hand; logs/implementation gets one line through `--log` only.
- GUARDED entries also checked: RI-002 (no value defaulted; grep above), RI-003 (year-end and first/last fixtures with PINNED preconditions), RI-006 (counts copied from pytest, the runner's ROWS lines and `git status`), RI-007 (code and 05 in one commit, f001259), RI-008 (python3.11 builtin compile above), RI-012 (whole-line asserts), RI-015/RI-016 (env guard check lines, mutants.py BASE and sha256 FILE lines), RI-018 (the known red line is named, not counted against this build).

RI-001: ESCALATED, unchanged; 145's checks are measured on the shipped table (C3 test); near miss for A1: Finding F-1 (full-year edge shift survives).
RI-003: GUARDED; 145 adds the year-end and first/last holiday fixtures and table-shape refusals (136's follow-up).
RI-002: GUARDED; 145 closes the 136 near miss (holidays [] / {} and covers lo>hi now refused with named lines).

Files changed this round, counted by command (item 123):
In this checkout, after the build commit f001259 (the build files are committed, so they no longer show):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
I committed the build (f001259) before running the count, so the same commands were run on the round's uncommitted state, rebuilt in the scratch worktree of the parent fd7b0fb (/home/claude/scratch/i2-145-r1-_33qau30/wt-parent, clean before: `git status --porcelain | wc -l` printed 0) after `git checkout f001259 -- scripts/recap_check.py tests/test_recap_check.py` there:
```
$ cd /home/claude/scratch/i2-145-r1-_33qau30/wt-parent && git rev-parse --short HEAD
fd7b0fb
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
M  scripts/recap_check.py
M  tests/test_recap_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both paths are from this round. The only other changed path in the main checkout, work/143/04-build-plan.md, is another agent's (item 143) and is under work/, so neither command lists it. Log field: `2 files changed`.
