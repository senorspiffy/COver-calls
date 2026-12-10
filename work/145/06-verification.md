# 06 Verification - 145
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /home/claude/scratch/i3-145-r1-k2h5xtrg

Round 1, I3, 2026-12-10. All runs in my own detached worktrees inside the scratch dir: `/home/claude/scratch/i3-145-r1-k2h5xtrg/wt` at 3ee461e (build f001259 + 05 + I2 log) and `/home/claude/scratch/i3-145-r1-k2h5xtrg/wt-base` at fd7b0fb (the build's first parent), never in the main checkout (a concurrent I2 for 143 edits files there). No `git stash` anywhere.

## I1 audit (plan vs research)
- 04 follows 03's map step by step: the Rule trace covers every 03 rule (Done 1/2, Design FOR 1-3, AGAINST 1, R3 (A)-(C), steps 1-7, Missing inputs, Feasibility); the three DROPPED rows each give a reason taken from 03 (no mutant needs R1 (E); early-close weekday checks unused; bot.py validator outside the self-merge constraint).
- I1's changes C1-C6 are sourced: C1 (loop shape) and C2 (`partial-2026`) are reasoned from the conjunct keys and worked in S-I1, which I re-checked against the code (covers 2026-12-26..2028-12-31 -> `start 2026-11-11 < lo` -> the covers line; with operand 1 dropped -> `no holiday in 2026`; my run: k13 KILLED by exactly `[partial-2026]`). C3 is RI-001's dated count. C4/C6 come from Extra research 1 (Python docs, 3.11 `fromisoformat` change). Extra research 2 cites a 2.3 docs page, labelled "supporting only"; no test depends on it. No unsourced addition.
- One planned killer was wrong in 04: c5 `gt` keys (k15, k18) "killed by twelve". Measured (05 deviation 2, and my runs below): twelve passes; no-2026/no-2027/no-2028 plus partial-2026 / partial-2028 kill them. 04 also names no killer for c5 `d.year == y` -> `<=` / `>=` (k22, k23); both are KILLED by no-20xx legs. Not a FAIL: every row is killed by a pinned leg.

## I2 audit (build vs plan)
- `scripts/recap_check.py`: `git diff fd7b0fb 3ee461e` matches 04 Files 1 line by line: `_invalid` helper with its docstring; try block in 04's order and shape (c0, c1, unpack to `lo, hi`, c2, holidays list check (TypeError, unchanged), parse, c3, c4 loop, c5 loop over `range(lo.year, hi.year + 1)`, c6, early parse, `holiday_set`, c7 loop); except tuple and `unreadable (<Name>)` unchanged; nothing assigned into `table`; L200 `{**table, "holidays": hol}` unchanged; the 03 sentence added to the `_check` docstring word for word; module docstring unchanged.
- `tests/test_recap_check.py`: 22 `_bad_table` legs exactly as 04 lists them (each on the fresh `json.loads` copy); `BAD_LEGS` keeps the 10 old tuples byte-equal and appends the 7 with 04's names/exceptions; `INVALID_LEGS` has the 14 legs with 04's whole lines; the 3 date fixtures with the PINNED precondition asserts; `test_shipped_table_passes_145_checks` pins {2026: 10, 2027: 10, 2028: 9}, 29 of 29 inside, 5 early closes, 0 overlaps, TWELVE exit 0. `_trading_days` (05 deviation 5) is a test helper building T-yearend's 9 files, with `len(files) == 9` asserted. No other change (diff stat: 2 code files + 05 + 1 log line).
- Connectivity re-done: `_invalid` has 8 callers in `_check` (`grep -c '_invalid(' scripts/recap_check.py` = 9 incl. the def); `_check` is called by `main`; every new leg name appears in `BAD_LEGS` or `INVALID_LEGS` (the no-2026/2027/2028 branch is shared); `INV`, `PINNED`, `_trading_days` each used. Output consumer: `main` prints `RECAP: not checked (...)` exit 1, read by the A1 daily audit (unchanged).
- Grep reasons in 05 checked: the missing-data grep over the two changed files prints the same 2 pre-existing lines (L55, L153; not in the diff); `git diff fd7b0fb 3ee461e -- ccbot config | wc -l` = 0.
- Data-hole edges: the year edges of the table are covered at the ends (T-first-holiday: start == lo, first holiday EXTRA; T-last-holiday: last holiday not due; holiday-after-covers past the end; partial-2026 / partial-2028 partial years at both ends; T-yearend across the 2026/2027 gap). Gap one day inside a year edge: not covered (F-1 below).
- RI-012 (item 059): no code classifies text by substring; new tests assert whole lines (`out == [line]`). No text matcher added, so no negative test is owed.
- Item 062: no simulator or replay. Rule the person follows (001): unchanged (audit script only).
- Real-data trigger: no TRIGGER/TRIGGER_DIRS file changed (config/holidays.json read only), so no Real-data TOTAL line is owed and no head run is needed.

### F-1 (I2's finding): h-c1 to h-c4 survive. Judgment: real test gap, not EQUIVALENT; not a FAIL of this round; follow-up for A1.
- Re-run: my runner (run 12/13 below) gives the same result as 05: h-c1, h-c2, h-c3, h-c4 SURVIVED, 0 failed of 69.
- Not EQUIVALENT. Probe in my worktree (a temporary test appended to tests/test_recap_check.py, then `git checkout HEAD -- tests/test_recap_check.py scripts/recap_check.py`, `git status --porcelain | wc -l` = 0 after): two legs with TWELVE at 2026-11-29, asserting exit 0 and no `invalid` line. `lo-jan-02`: covers ["2026-01-02", "2028-12-31"], 2026 entries dropped. `hi-dec-30`: covers ["2026-01-01", "2028-12-30"], 2028 entries dropped. Pyc dir check: `True /home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-dv4ip5he`. Results: unmutated 2 passed; `date(y, 1, 2)` and `date(y, 2, 1)`: `[lo-jan-02]` FAILED (2026 counted full, `invalid (no holiday in 2026)`); `date(y, 12, 30)` and `date(y, 11, 30)`: `[hi-dec-30]` FAILED. So one leg per edge kills all 4.
- Why PASS anyway: these 4 rows are not in 04's or 03's mutant list (04: "Every planned mutant row (I3-d, I3-e, a5, a6, M-lo, M145-1..15, h-range, and every conjuncts key) is KILLED"); all 46 planned rows are KILLED, and 04's own Done items hold. I2 added h-c1..h-c4 under the NOT LISTED rule and reported them as a finding instead of writing an unplanned leg, as i2 should. Precedent: 136 I3 PASS r1 sent its two surviving extra rows (I3-d, I3-e) to A1 as a follow-up, which became this item. A1 decides whether the two legs are a new item.
- Side observation from the same probe (design, not a defect of this build): with covers starting 2026-01-02 and no 2026 holidays, the unmutated code reports `RECAP ABSENT: 2026-11-26 (Thu)` (exit 0, expected 13), i.e. a partially covered year with no holidays is not refused and a holiday is called absent. This is 03 Design FOR 3 / AGAINST 3 ("count only fully covered years"), accepted in the plan; listed for A1.

## Tests re-run (output)
Item-107 check line (the env used for every Python run below, set on each command):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4
```
No `-I` / `-E` command was run.

tests/test_recap_check.py at 3ee461e:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 -m pytest -q -p no:cacheprovider tests/test_recap_check.py
.....................................................................    [100%]
69 passed in 1.72s
```
Full suite at 3ee461e (wt):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1913 passed, 1 skipped in 316.54s (0:05:16)
```
Same counts as 05 (05 quoted: "1 failed, 1913 passed, 1 skipped in 303.05s"). The failing test's non-`complete` lines in its assert, read whole: `122: I3 FAIL`, `143: I3 FAIL`, `144: in progress (FULL: next 05)`, `145: in progress (FULL: next 06)`, `BRANCH FAIL: 143`, `I3 FAIL: 122, 143`, `LOOP LIMIT: 122 (round 4 ...)`; `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `STASH: none`, `SKIPPED: none`. Each red line names an item sent back (122, 143) or 122's loop limit, present at the parent too (05's parent diff): the expected repo-state failure (items 071, 143), not a defect of this build. 05's `INCOMPLETE: 145 (no log line for I2)` is gone at 3ee461e.
Oldest Python (RI-008): `python3.10` is not on PATH, `python3.11` is (`/usr/bin/python3.11`); `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran and passed (`1 passed, 8 deselected` with `-k oldest`), not skipped.

check_handoff (03 exists):
```
$ python3 scripts/check_handoff.py 145
sources count (unique URLs in 01-research.md): 4
fact-check rows: 54
totals line: 54 rows -> 47 as-is, 6 fixed, 1 removed
PASS
exit 0
```

Real run on the recap ref, same `--now` (taken once from `date -u`) at the parent and at the head:
```
$ (wt-base at fd7b0fb, then wt at 3ee461e) PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-12-10T00:40:57+00:00
wt-base exit 0
wt exit 0
$ cmp real-wt-base.txt real-wt.txt; echo "cmp exit $?"
cmp exit 0
RECAP: origin/claude/project-thread-f64g3k @f936894: expected 19 (2026-11-11..2026-12-08), present 19, absent 0
RECAP ABSENT: none
RECAP NOT YET DUE: 2026-12-09 (Wed), due 2026-12-10 10:30 UTC, no file yet
```

Compound checks (04: scripts/recap_check.py::_check, try block L165-L193, read with `grep -n` at 3ee461e). `--check` on 05:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 165-193 --check work/145/05-build-report.md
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

Mutants: my own rows (generator `/home/claude/scratch/i3-145-r1-k2h5xtrg/rows/gen.py`, which exits 1 unless each anchor occurs exactly once in scripts/recap_check.py at 3ee461e): one row per conjuncts key (k01-k25, first cell = the key), the 04 ids I3-d, I3-e, a5, a6, M-lo, M145-1..15, h-range, and I2's hand rows h-c1..h-c4. Ref 3ee461e holds the build and 05 (items 053, 124). 05's own runner lines are quoted only in prose: its last run printed "ROWS 2" and its base line "BASE exit 0 | 69 ids | f00125962c76 | 69 passed, 0 skipped"; my rows give the same outcome for every id 05 ran (46 KILLED, h-c1..h-c4 SURVIVED). No row is EQUIVALENT.

Run 01: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-01.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
SCRATCH created /home/claude/scratch/i3-145-r1-k2h5xtrg/mut
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgpgy8vo/pyc-base-m8fkcn3_
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k01 KILLED | 58 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgpgy8vo/pyc-0-8qo_k31a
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
k02 KILLED | 55 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgpgy8vo/pyc-1-xh657g2w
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
k03 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgpgy8vo/pyc-2-kpqg8mfz
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
k04 KILLED | 51 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgpgy8vo/pyc-3-nd3go_tx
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

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/not@+11.1:drop | k01 | `if not isinstance(table, dict):` -> `if isinstance(table, dict):` | KILLED | 58 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/not@+13.1:drop | k02 | `if not isinstance(table["covers"], list):` -> `if isinstance(table["covers"], list):` | KILLED | 55 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/cmp@+16.1:ge | k03 | `if lo > hi:` -> `if lo >= hi:` | KILLED | test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-one-day] |
| _check/cmp@+16.1:le | k04 | `if lo > hi:` -> `if lo <= hi:` | KILLED | 51 ids (fenced above) | yes: test_twelve_recaps_none_absent |

Run 02: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-02.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp7s6fjpry/pyc-base-blal40w2
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k05 KILLED | 46 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp7s6fjpry/pyc-0-zwud0kmf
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
k06 KILLED | 41 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp7s6fjpry/pyc-1-7y4paztp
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
k07 KILLED | 40 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp7s6fjpry/pyc-2-rfpohbab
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
k08 KILLED | 38 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp7s6fjpry/pyc-3-y8ov9t95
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

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/not@+18.1:drop | k05 | `if not isinstance(table["holidays"], list):` -> `if isinstance(table["holidays"], list):` | KILLED | 46 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/not@+21.1:drop | k06 | `if not hol:` -> `if hol:` | KILLED | 41 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/not@+24.1:drop | k07 | `if not lo <= d <= hi:` -> `if lo <= d <= hi:` | KILLED | 40 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/cmp@+24.1:lt | k08 | `if not lo <= d <= hi:` -> `if not lo < d <= hi:` | KILLED | 38 ids (fenced above) | yes: test_twelve_recaps_none_absent |

Run 03: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-03.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvsk6qhek/pyc-base-21kpfsxw
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k09 KILLED | 40 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvsk6qhek/pyc-0-gapvcuyv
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
k10 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvsk6qhek/pyc-1-_fume4se
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
k11 KILLED | 40 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvsk6qhek/pyc-2-oux2uqqs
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
k12 KILLED | 37 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvsk6qhek/pyc-3-qc7zic2x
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

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+24.1:gt | k09 | `if not lo <= d <= hi:` -> `if not lo > d <= hi:` | KILLED | 40 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/cmp@+24.2:lt | k10 | `if not lo <= d <= hi:` -> `if not lo <= d < hi:` | KILLED | test_holidays_table_invalid_not_checked[covers-hi-last-holiday], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-hi-last-holiday] |
| _check/cmp@+24.2:gt | k11 | `if not lo <= d <= hi:` -> `if not lo <= d > hi:` | KILLED | 40 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/and@+27.1:swap | k12 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) or date(y, 12, 31) <= hi or not any(d.year == y for d in hol):` | KILLED | 37 ids (fenced above) | yes: test_twelve_recaps_none_absent |

Run 04: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-04.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpatpslvlj/pyc-base-phfvhlsu
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k13 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpatpslvlj/pyc-0-ofkibz75
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
k14 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpatpslvlj/pyc-1-j91ttp8t
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
k15 KILLED | 4 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpatpslvlj/pyc-2-6onvyce1
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
k16 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpatpslvlj/pyc-3-d22betdd
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/opnd@+27.1:drop | k13 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[partial-2026] | yes: test_holidays_table_invalid_not_checked[partial-2026] |
| _check/cmp@+27.1:lt | k14 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo < date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2026] | yes: test_holidays_table_invalid_not_checked[no-2026] |
| _check/cmp@+27.1:gt | k15 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo > date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028], test_holidays_table_invalid_not_checked[partial-2026] | no (killed by: test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028], test_holidays_table_invalid_not_checked[partial-2026]) |
| _check/opnd@+27.2:drop | k16 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[partial-2028] | yes: test_holidays_table_invalid_not_checked[partial-2028] |

Run 05: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-05.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmplqg90_o_/pyc-base-hsblrm1g
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k17 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmplqg90_o_/pyc-0-fpa16zfo
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k18 KILLED | 4 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmplqg90_o_/pyc-1-6pf38ayf
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k19 KILLED | 37 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmplqg90_o_/pyc-2-e36bkxfu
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
k20 KILLED | 38 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmplqg90_o_/pyc-3-twrp7gpq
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

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+27.2:lt | k17 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) < hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2028] |
| _check/cmp@+27.2:gt | k18 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) > hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028], test_holidays_table_invalid_not_checked[partial-2028] | no (killed by: test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028], test_holidays_table_invalid_not_checked[partial-2028]) |
| _check/opnd@+27.3:drop | k19 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi:` | KILLED | 37 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| _check/not@+27.1:drop | k20 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and any(d.year == y for d in hol):` | KILLED | 38 ids (fenced above) | yes: test_twelve_recaps_none_absent |

Run 06: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-06.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp3m4pcysd/pyc-base-9e4l5x3z
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k21 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp3m4pcysd/pyc-0-v6dculne
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k22 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp3m4pcysd/pyc-1-9kk4zfna
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
k23 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp3m4pcysd/pyc-2-ckt2k5lt
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
RESTORED scripts/recap_check.py sha256 5111450d674d
k24 KILLED | 35 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp3m4pcysd/pyc-3-8p48luw8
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

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+27.3:ne | k21 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year != y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2027] |
| _check/cmp@+27.3:le | k22 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year <= y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028] | not named in 04; KILLED by the ids listed |
| _check/cmp@+27.3:ge | k23 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year >= y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027] | not named in 04; KILLED by the ids listed |
| _check/not@+30.1:drop | k24 | `if not isinstance(ec, list):` -> `if isinstance(ec, list):` | KILLED | 35 ids (fenced above) | yes: test_twelve_recaps_none_absent |

Run 07: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-07.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpfylbp47f/pyc-base-ig0g5tg5
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
k25 KILLED | 32 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpfylbp47f/pyc-0-k_j6q483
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
I3-d KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpfylbp47f/pyc-1-6ug82e8v
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-first-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
I3-e KILLED | 4 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpfylbp47f/pyc-2-7n9jb8ow
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-last-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
    FAILED tests.test_recap_check::test_last_holiday_not_due
RESTORED scripts/recap_check.py sha256 5111450d674d
a5 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpfylbp47f/pyc-3-38dbt1xu
    FAILED tests.test_recap_check::test_first_holiday_is_extra
    FAILED tests.test_recap_check::test_last_holiday_not_due
    FAILED tests.test_recap_check::test_year_end_span
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| _check/cmp@+35.1:not-in | k25 | `if e in holiday_set:` -> `if e not in holiday_set:` | KILLED | 32 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| I3-d | I3-d | `hol = [date.fromisoformat(x) for x in table["holidays"]]` -> `hol = [date.fromisoformat(x) for x in table["holidays"][1:]]` | KILLED | test_first_holiday_is_extra, test_holidays_table_bad_not_checked[holiday-first-month-13], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_bad_not_checked[holiday-first-month-13], test_first_holiday_is_extra |
| I3-e | I3-e | `hol = [date.fromisoformat(x) for x in table["holidays"]]` -> `hol = [date.fromisoformat(x) for x in table["holidays"][:-1]]` | KILLED | test_holidays_table_bad_not_checked[holiday-last-month-13], test_holidays_table_invalid_not_checked[covers-one-day], test_holidays_table_invalid_not_checked[holiday-after-covers], test_last_holiday_not_due | yes: test_holidays_table_bad_not_checked[holiday-last-month-13], test_last_holiday_not_due |
| a5 | a5 | `r = recap_status(files, now, {**table, "holidays": hol}, tz)` -> `r = recap_status(files, now, {**table, "holidays": [h for h in hol if h.month == 11]}, tz)` | KILLED | test_first_holiday_is_extra, test_last_holiday_not_due, test_year_end_span | yes: test_year_end_span, test_first_holiday_is_extra, test_last_holiday_not_due |

Run 08: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-08.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpwfm0ed5v/pyc-base-y3lr9l00
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
a6 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpwfm0ed5v/pyc-0-2jmlgim7
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-dict]
RESTORED scripts/recap_check.py sha256 5111450d674d
M-lo KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpwfm0ed5v/pyc-1-dyk137ve
    FAILED tests.test_recap_check::test_first_holiday_is_extra
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-1 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpwfm0ed5v/pyc-2-w4mk96h4
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[table-list]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-2 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpwfm0ed5v/pyc-3-ax9ah62n
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-dict]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| a6 | a6 | `if not isinstance(table["holidays"], list):` -> `if not isinstance(table["holidays"], (list, dict)):` | KILLED | test_holidays_table_bad_not_checked[holidays-dict] | yes: test_holidays_table_bad_not_checked[holidays-dict] |
| M-lo | M-lo | `if start < lo or et_now > hi:` -> `if start <= lo or et_now > hi:` | KILLED | test_first_holiday_is_extra | yes: test_first_holiday_is_extra |
| M145-1 | M145-1 | `if not isinstance(table, dict):` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[table-list] | yes: test_holidays_table_invalid_not_checked[table-list] |
| M145-2 | M145-2 | `if not isinstance(table["covers"], list):` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[covers-dict] | yes: test_holidays_table_invalid_not_checked[covers-dict] |

Run 09: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-09.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgucjff0/pyc-base-pvm98y3o
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
M145-3 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgucjff0/pyc-0-1yj1uxb6
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-reversed]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-4 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgucjff0/pyc-1-fe_s7aen
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-5 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgucjff0/pyc-2-y1thb6sc
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holidays-empty-list]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-6 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpvgucjff0/pyc-3-r_c_cmdm
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[holiday-after-covers]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-3 | M145-3 | `if lo > hi:` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[covers-reversed] | yes: test_holidays_table_invalid_not_checked[covers-reversed] |
| M145-4 | M145-4 | `if lo > hi:` -> `if lo >= hi:` | KILLED | test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-one-day] |
| M145-5 | M145-5 | `if not hol:` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[holidays-empty-list] | yes: test_holidays_table_invalid_not_checked[holidays-empty-list] |
| M145-6 | M145-6 | `if not lo <= d <= hi:` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[holiday-after-covers] | yes: test_holidays_table_invalid_not_checked[holiday-after-covers] |

Run 10: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-10.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp5rqyt55s/pyc-base-gvrta0cm
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
M145-7 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp5rqyt55s/pyc-0-pqw6hc6w
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-hi-last-holiday]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[covers-one-day]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-8 KILLED | 38 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp5rqyt55s/pyc-1-0g_n_e1j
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
M145-9 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp5rqyt55s/pyc-2-97nm8e1p
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2027]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-10 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp5rqyt55s/pyc-3-65vjqcl_
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2026]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-7 | M145-7 | `if not lo <= d <= hi:` -> `if not lo <= d < hi:` | KILLED | test_holidays_table_invalid_not_checked[covers-hi-last-holiday], test_holidays_table_invalid_not_checked[covers-one-day] | yes: test_holidays_table_invalid_not_checked[covers-hi-last-holiday] |
| M145-8 | M145-8 | `if not lo <= d <= hi:` -> `if not lo < d <= hi:` | KILLED | 38 ids (fenced above) | yes: test_twelve_recaps_none_absent |
| M145-9 | M145-9 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[no-2026], test_holidays_table_invalid_not_checked[no-2027], test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2027] |
| M145-10 | M145-10 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo < date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2026] | yes: test_holidays_table_invalid_not_checked[no-2026] |

Run 11: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-11.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp0pf9pv30/pyc-base-1xhjhbr7
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
M145-11 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp0pf9pv30/pyc-0-nor1tm9u
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-12 KILLED | 2 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp0pf9pv30/pyc-1-wdgbfg7t
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2026]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[partial-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-13 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp0pf9pv30/pyc-2-i4qt4cua
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-closes-str]
RESTORED scripts/recap_check.py sha256 5111450d674d
M145-14 KILLED | 3 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmp0pf9pv30/pyc-3-z1e9h_gx
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[early-close-month-13]
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-11 | M145-11 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 31) < hi and not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2028] |
| M145-12 | M145-12 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if not any(d.year == y for d in hol):` | KILLED | test_holidays_table_invalid_not_checked[partial-2026], test_holidays_table_invalid_not_checked[partial-2028] | yes: test_holidays_table_invalid_not_checked[partial-2028] |
| M145-13 | M145-13 | `if not isinstance(ec, list):` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[early-closes-str] | yes: test_holidays_table_invalid_not_checked[early-closes-str] |
| M145-14 | M145-14 | `early = [date.fromisoformat(x) for x in ec]` -> `early = list(ec)` | KILLED | test_holidays_table_bad_not_checked[early-close-int], test_holidays_table_bad_not_checked[early-close-month-13], test_holidays_table_invalid_not_checked[early-close-holiday] | yes: test_holidays_table_bad_not_checked[early-close-month-13] |

Run 12: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-12.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpadsbvulv/pyc-base-1z2t3745
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
M145-15 KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpadsbvulv/pyc-0-2b8xbye5
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[early-close-holiday]
RESTORED scripts/recap_check.py sha256 5111450d674d
h-range KILLED | 1 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpadsbvulv/pyc-1-bk3h0dad
    FAILED tests.test_recap_check::test_holidays_table_invalid_not_checked[no-2028]
RESTORED scripts/recap_check.py sha256 5111450d674d
h-c1 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpadsbvulv/pyc-2-maq75amb
RESTORED scripts/recap_check.py sha256 5111450d674d
h-c2 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpadsbvulv/pyc-3-gn015m4k
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 4
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| M145-15 | M145-15 | `if e in holiday_set:` -> `if False:` | KILLED | test_holidays_table_invalid_not_checked[early-close-holiday] | yes: test_holidays_table_invalid_not_checked[early-close-holiday] |
| h-range | h-range | `for y in range(lo.year, hi.year + 1):` -> `for y in range(lo.year, hi.year):` | KILLED | test_holidays_table_invalid_not_checked[no-2028] | yes: test_holidays_table_invalid_not_checked[no-2028] |
| h-c1 | h-c1 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 2) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` | SURVIVED | none | none planned (hand row, F-1) |
| h-c2 | h-c2 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 2, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` | SURVIVED | none | none planned (hand row, F-1) |

Run 13: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/mutants.py --ref 3ee461e --rows /home/claude/scratch/i3-145-r1-k2h5xtrg/rows/chunk-13.json --paths tests/test_recap_check.py --scratch /home/claude/scratch/i3-145-r1-k2h5xtrg/mut --timeout 300` (run from the worktree /home/claude/scratch/i3-145-r1-k2h5xtrg/wt; the last `exit` line was appended by the shell):
```
REF 3ee461e = 3ee461e51dc90de6b3eb011c4d8b393663d27b43
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3ee461e51dc9:pyproject.toml
FILE scripts/recap_check.py sha256 5111450d674d1f498df44f2a608f774bd7163faba934455ddea96b67e97f50a6 == 3ee461e51dc9:scripts/recap_check.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 3ee461e51dc9:tests/conftest.py
FILE tests/test_recap_check.py sha256 64940c59657ded0774f7fb140ffdd6bfef2377d08517c88d2f58f115d40d1329 == 3ee461e51dc9:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpbrkjqugx/pyc-base-qwdz4s5c
BASE exit 0 | 69 ids | 3ee461e51dc9 | 69 passed, 0 skipped
h-c3 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpbrkjqugx/pyc-0-jsp86snu
RESTORED scripts/recap_check.py sha256 5111450d674d
h-c4 SURVIVED | 0 failed of 69 ids | ENV True /home/claude/scratch/i3-145-r1-k2h5xtrg/mut/tmpbrkjqugx/pyc-1-95lowpz_
RESTORED scripts/recap_check.py sha256 5111450d674d
ROWS 2
exit 0
```

Mutant base: 69 ids at 3ee461e51dc9
Mutant rows: 2

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) | 04 killer in failed set |
|---|---|---|---|---|---|
| h-c3 | h-c3 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 12, 30) <= hi and not any(d.year == y for d in hol):` | SURVIVED | none | none planned (hand row, F-1) |
| h-c4 | h-c4 | `if lo <= date(y, 1, 1) and date(y, 12, 31) <= hi and not any(d.year == y for d in hol):` -> `if lo <= date(y, 1, 1) and date(y, 11, 30) <= hi and not any(d.year == y for d in hol):` | SURVIVED | none | none planned (hand row, F-1) |

`--check` on this 06 (run after the tables above were written):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 165-193 --check /home/claude/cover-calls/work/145/06-verification.md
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

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat fd7b0fb 3ee461e`: logs/implementation/2026-12-10.md, scripts/recap_check.py, tests/test_recap_check.py, work/145/05-build-report.md; no TRIGGER or TRIGGER_DIRS file; `git diff fd7b0fb 3ee461e -- ccbot config` is 0 lines)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-017 (open/ESCALATED), and RI-002, RI-003, RI-006, RI-007, RI-008, RI-012, RI-015, RI-016, RI-018 (GUARDED)
- RI-001 (ESCALATED): the new filters' counts on the shipped file are measured and pinned (`test_shipped_table_passes_145_checks`, 10/10/9, 29 of 29 inside, 0 of 5 overlaps; passes in my run); fixture windows pinned by whole-output asserts. Near miss for A1, not counted: F-1, the full-year edge is pinned only at equality (h-c1..h-c4 survive; one leg per edge kills them, probe above). RI-001: ESCALATED, unchanged.
- RI-014 (OPEN): `_git` unchanged; every new test fakes it with `_fake_git`; no clone-depth input. My check_pipeline run is in a full (non-shallow) worktree.
- RI-017 (OPEN): this 06 has one HTML comment-free structure from the template; the only shared log touched is logs/implementation via `--log`.
- RI-002: no value defaulted; every bad shape is a named exit-1 line (14 INVALID + 17 BAD legs pass; 46 rows KILLED). RI-003: year-end and first/last fixtures with PINNED preconditions (kill I3-d, I3-e, a5, M-lo). RI-006: Mutant rows/base copied by script from the fenced runner lines; counts from pytest. RI-007: build and 05 in f001259, I2 log in 3ee461e; mutants at 3ee461e. RI-008: oldest-python compile test ran (python3.11) and passed. RI-012: no text classifier added. RI-015/016: env check line above; runner FILE sha256 lines equal the blobs at 3ee461e, CLEAN 0 lines, RESTORED after each row. RI-018: the known red line is named and judged line by line above.

## Pipeline line (step 2)
check_pipeline line: `145: awaiting A1 (FULL)`

Run in my worktree at 272c056 (this 06, 07 and the I3 log line committed), `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-145-r1-k2h5xtrg/pyc-7kge7bp4 python3 scripts/check_pipeline.py`, exit 1 for the other items' lines: `AWAITING A1: 145`, `I3 FAIL: 122, 143`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `UNCOMMITTED STEP: none`, `STASH: none`, `SKIPPED: none`; `LOG TIME:` and `LOG BATCH:` do not name 145.

## Sent back / sent to Audit
PASS round 1, sent to audit (07-audit-task.md). Nothing sent back. For A1: F-1 (h-c1..h-c4 survive; two legs `lo-jan-02` / `hi-dec-30` would kill all four) and the partial-year design observation, both as follow-up candidates; 04's wrong killer names for k15/k18 (no effect on outcome).
