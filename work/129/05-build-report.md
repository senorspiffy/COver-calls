# 05 Build report - 129
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g

Base: branch daily-fixes/2026-11-29. 04 was written at 6d028a3; HEAD at the build start was 217bdf5 and moved during the build to 51a2114 (other items' I1/I2/R3 step commits for 124, 125, 126, 127; each changes `work/<its ID>/` and `logs/` only, plus 127's own two files, none of which this item touches). git version 2.43.0, Python 3.13.18 (pytest runs), python3.11 for py_compile. One worktree `wt` inside the scratch dir (`git worktree add --detach` at fec90bb plus this build's four files, sha256 equal to the main checkout; removed after the mutant run). No `git stash`, no checkout switch, no other item's file touched.

## S1 gate (before any edit, after `git fetch origin`, exit 0)
```
$ git rev-parse --short origin/claude/project-thread-f64g3k; echo "exit $?"
40babdc
exit 0
$ git ls-tree -r --name-only --full-tree origin/claude/project-thread-f64g3k journal/recaps; echo "exit $?"
journal/recaps/2026-11-11.md
journal/recaps/2026-11-12.md
journal/recaps/2026-11-13.md
journal/recaps/2026-11-16.md
journal/recaps/2026-11-17.md
journal/recaps/2026-11-18.md
journal/recaps/2026-11-19.md
journal/recaps/2026-11-20.md
journal/recaps/2026-11-23.md
journal/recaps/2026-11-24.md
journal/recaps/2026-11-25.md
journal/recaps/2026-11-27.md
exit 0
```
12 names, as 04 predicts (11-11..13, 16..20, 23..25, 27; no 2026-11-26.md, no file after 11-27). The gate holds and nothing goes back to I1.

## Changes made (file: what changed)
- scripts/recap_check.py (new, 04 Files 1): the read-only checker. It has `REPO` and the `sys.path` insert (C6), `NY`, `WEEKDAYS`, `NAME`, `PREFIX`, `NotChecked`, `parse_listing`, `due`, `recap_status` (C4 sets, with `expected`/`present`/`absent`/`not_yet_due`/`extra` as sorted date lists and the summary printing their lengths), `fmt_utc`, `wd`, `_git` (C3 listing command, OSError/non-zero exit become `NotChecked`), and `main` (argparse; a `--ref` starting with `-` exits 2; `--now` with a `Z` suffix accepted (C2); a naive or unparsable `--now` exits 2 with `--now needs a UTC offset`). There are three small helpers that 04 does not name: `report_lines` (the output lines in the 03 step-2 order), `_parse_now` and `_check` (zoneinfo, then holidays, then rev-parse, then ls-tree, then `recap_status`). They split `main` up and add no behaviour.
- tests/test_recap_check.py (new, 04 Files 2): T1-T16 (29 collected ids). The output legs fake `rc._git` (`_fake_git`), so no git runs. T8-T10 use real temp repos (`NO_GIT`).
- .claude/agents/a1-auditor.md (04 Files 3): the `A1_RECAP` bullet, inserted by text right after the `   - Run \`python3 scripts/check_pipeline.py\` after \`git fetch origin\`.` bullet and before `   - Open pull requests (item 034, RI-009)`. The text is word for word as planned. Both anchors were found as planned.
- templates/daily-audit.md (04 Files 4): the two lines go right after `## Log integrity (missing files, skipped steps, stuck items)`. The text is word for word as planned.

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
2
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
2
$ git diff --stat HEAD
 .claude/agents/a1-auditor.md | 1 +
 templates/daily-audit.md     | 2 ++
 2 files changed, 3 insertions(+)
$ git diff --stat HEAD -- ccbot/ config/ | wc -l
0
```
4 files changed: 2 new and 2 edited, matching 04's Expected result.

## Connectivity check
- [x] every new function/rule is used. `main` calls `_check`. `_check` calls `ZoneInfo`, `expiries.load_holidays`, `_git` (twice), `parse_listing`, `recap_status` and `report_lines`. `report_lines` calls `due`, `fmt_utc` and `wd`. `_parse_now` is called by `main`. The script is called by the new a1 bullet, and the template section receives its output. T12 pins both texts.
- [x] every input has a source, every output has a consumer. The inputs are the git ref (`--ref`, a1 bullet), the time (`--now` or the UTC clock), config/holidays.json (`expiries.load_holidays`) and the tz database. The stdout lines and exit code go to the A1 daily report "Recap branch" section. Only ABSENT lines go to "For the person".
- [x] every branch ends in a defined result:
  - no dated file: `not checked`, exit 1 (T10).
  - start after ET(now): `not checked` (T11 `start-after-now`).
  - outside covers: `not checked` naming the year (T11).
  - tz missing: `not checked` (T11 tz test).
  - holidays unreadable: `not checked` (T16).
  - git missing, failed or ref absent: `not checked` (T8, T9).
  - naive, unparsable or `-`-prefixed input: exit 2 (T13).
  - 0 expected: the `(none due)` summary branch. A defined line, but not pinned by a test (see Deviations).
  - 0 absent: `RECAP ABSENT: none` (T1).
  - naive `now` into `recap_status`: `ValueError` (T13 Z test).
- [x] no leftover TODOs or unused files. The grep below finds no TODO or FIXME. Both new files are used, and the scratch runner lives outside the repo.

Missing-data policy:
```
$ grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l
38
$ grep -nE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)|: float = 0|TODO|FIXME" scripts/recap_check.py tests/test_recap_check.py
scripts/recap_check.py:49:        m = NAME.fullmatch(rest) if rest is not None and "/" not in rest else None
scripts/recap_check.py:146:    return now if now.tzinfo is not None and now.utcoffset() is not None else None
```
- All 38 ccbot/ hits already existed. ccbot/ is unchanged, so there are 0 new or changed hits there.
- L49 (new): a name that fails this test goes to OTHER. It is never a date and never a pass (T7, M11).
- L146 (new): a `--now` without an offset gives None, which `main` turns into exit 2 (T13). Nothing is defaulted.
- No dataclass exists and no numeric default was added.
- The `>=`/`<` tests compare aware datetimes or dates only, never NaN. `not_yet_due` is written `not now >= due(...)`, so it is the exact complement of `expected` (M5 shows that only the expected side moved).

Feasibility numbers (measured by tests that pass on the build):
- trading days: 251 in each of 2026, 2027 and 2028, 753 in total.
- months: Nov/Dec 2026 = 20/22, 2027 = 21/22, 2028 = 21/20.
- 2026-11-11..11-27: 12 trading days, equal to the S1 set (T14).
- due rule: 5 of 5 weekdays (Mon-Fri) map to D+1 (Tue-Sat) at 05:30 America/New_York, which is 10:30 UTC (T15).
- DST: 2027-03-15 is due at 09:30 UTC (T5).

## Test output (pasted, not summarized)
### New tests (main checkout, build applied)
```
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider -rs tests/test_recap_check.py 2>&1 | tail -30
.............................                                            [100%]
29 passed in 1.03s
```
0 skipped (git present).

### Full suite, collected delta and py_compile
```
$ python3 -m pytest --collect-only -q -p no:cacheprovider   (before any edit, HEAD 217bdf5)
1291 tests collected in 0.39s
$ python3 -m pytest -q > full_build.txt 2>&1; echo "exit $?"; tail -4 full_build.txt
exit 1
tests/test_pipeline_check.py:245: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1318 passed, 1 skipped in 135.06s (0:02:15)
$ python3 -m pytest --collect-only -q -p no:cacheprovider   (build)
1320 tests collected in 0.44s
$ diff <ids before> <ids after> | grep -c '^>'                 # added ids
29
$ diff <ids before> <ids after> | grep '^[<>]' | grep -vc 'test_recap_check.py'   # changed ids outside the new file
0
$ python3.11 -m py_compile scripts/recap_check.py tests/test_recap_check.py; echo "py_compile exit $?"
py_compile exit 0
```
Suite: 1 failed, 1318 passed, 1 skipped in 135.06s (0:02:15)

The collected delta is exactly the 29 new ids (1291 + 29 = 1320). No other id was added or removed. The one failure is `test_repo_pipeline_has_no_skipped_items`. Its asserted check_pipeline output (from full_build.txt) names `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122`, with `INCOMPLETE: none`, `SKIPPED: none`, and in-progress lines for the open items. 122 was sent back by I3 and its 06 is committed, so this failure is expected under item 071 and is not a defect of this build.

A separate `python3 scripts/check_pipeline.py` run after the suite exits 1 and prints `122: I3 FAIL (...)`, `I3 FAIL: 122`, `129: in progress (FULL: next 05)`, `RULES BRANCH: none`, `UNTRACKED CHANGE: none`, `STASH: none` and `SKIPPED: none`. It also printed `INCOMPLETE: 126 (no log line for R3)`, a transient state: the orchestrator's uncommitted work/126/03-handoff.md was in the tree at that moment, and 126's R3 step was committed (fec90bb) a minute later. That line does not come from 129.

### Real run (main checkout, build applied)
```
$ python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-11-29T23:59:00+00:00; echo "exit $?"
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 12 (2026-11-11..2026-11-27), present 12, absent 0
RECAP ABSENT: none
exit 0
$ python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k; echo "exit $?"
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 12 (2026-11-11..2026-11-27), present 12, absent 0
RECAP ABSENT: none
exit 0
$ date -u
Sun Nov 29 23:55:40 UTC 2026
```
This is the 04 Expected result. 2026-11-21 and 2026-11-26 are not listed, and there is no EXTRA, OTHER or NOT YET DUE line.

### Mutant table (scratch worktree `wt`, selection tests/test_recap_check.py)
Runner: `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/mut.py`, run as `python3 -I mut.py <wt> /home/claude/cover-calls <scratch>`. What it does, per run:
- Before any row (RI-016) it checks the sha256 of all 4 build files in `wt` against the main checkout.
- BASE is the unmutated build. It must exit 0 with no failure and a non-empty id set, or the runner stops.
- Each mutant asserts that its replaced text occurs exactly once. It then runs `--collect-only` and `python3 -m pytest -q -p no:cacheprovider -rf tests/test_recap_check.py`. Each run sets `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` (mkdtemp `pyc-`) and prints its `True <pyc dir>` env line (RI-015).
- It asserts that the collected ids equal BASE's and counts a kill only for ids that pass in BASE. It checks that the plan's named test is among the kills, then restores the file and re-checks its sha256.
- M14 runs only if `locale -a` lists a non-English locale.

First attempt (runner bug, not the build): BASE stored collected ids as `tests/test_recap_check.py::<id>` and the FAILED parse as `<id>`. Their intersection was empty, so every row printed `DEVIATION` with no kill lines, though each exited 1 (M1 7 failed, ..., M15 10 failed; kept as mut_out_attempt1.txt in the scratch dir). I fixed the id normalisation in the runner and re-ran every row. The build files did not change between the two runs (sha256 check). Whole output of the scored run:
```
files: worktree = main checkout build for scripts/recap_check.py, tests/test_recap_check.py, .claude/agents/a1-auditor.md, templates/daily-audit.md
== BASE (unmutated build)
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-fyu72nas
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-iaeum9yz
  exit 0; collected 29; 29 passed in 1.44s
== M1 (scripts/recap_check.py): holidays=None (Mon-Fri)
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-58gnq56l
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-tbrcw59t
  exit 1; collected 29 (= BASE); 7 failed, 22 passed in 1.24s
    FAILED test_due_boundary[10:29:59]
    FAILED test_due_boundary[10:30:00]
    FAILED test_early_close_day_is_due
    FAILED test_holiday_file_is_extra
    FAILED test_parse_listing_names
    FAILED test_single_branch_ref_not_checked
    FAILED test_twelve_recaps_none_absent
  OK (expected test_twelve_recaps_none_absent); restored: True
== M2 (scripts/recap_check.py): calendar days
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-lyt0b64f
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-xidyjzxs
  exit 1; collected 29 (= BASE); 10 failed, 19 passed in 1.48s
    FAILED test_covers_edges_and_tz[now-0459]
    FAILED test_dst_due_0930_utc
    FAILED test_due_boundary[10:29:59]
    FAILED test_due_boundary[10:30:00]
    FAILED test_early_close_day_is_due
    FAILED test_holiday_file_is_extra
    FAILED test_parse_listing_names
    FAILED test_real_addendum_2026_11_25
    FAILED test_single_branch_ref_not_checked
    FAILED test_twelve_recaps_none_absent
  OK (expected test_twelve_recaps_none_absent); restored: True
== M3 (scripts/recap_check.py): early_closes added to closed days
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-syznsyxi
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-zrv29yie
  exit 1; collected 29 (= BASE); 7 failed, 22 passed in 1.52s
    FAILED test_due_boundary[10:29:59]
    FAILED test_due_boundary[10:30:00]
    FAILED test_early_close_day_is_due
    FAILED test_holiday_file_is_extra
    FAILED test_parse_listing_names
    FAILED test_single_branch_ref_not_checked
    FAILED test_twelve_recaps_none_absent
  OK (expected test_early_close_day_is_due); restored: True
== M4 (scripts/recap_check.py): fixed UTC-5 instead of zoneinfo
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-lrxezukv
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-gv2tbvkk
  exit 1; collected 29 (= BASE); 2 failed, 27 passed in 1.39s
    FAILED test_covers_tz_missing_not_checked
    FAILED test_dst_due_0930_utc
  OK (expected test_dst_due_0930_utc); restored: True
== M5 (scripts/recap_check.py): now > due instead of >=
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-h91275zg
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-vl2ct5cf
  exit 1; collected 29 (= BASE); 1 failed, 28 passed in 1.38s
    FAILED test_due_boundary[10:30:00]
  OK (expected test_due_boundary[10:30:00]); restored: True
== M6 (scripts/recap_check.py): NotChecked prints RECAP ABSENT: none, exit 0
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-r348vj2b
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-otfca_6r
  exit 1; collected 29 (= BASE); 11 failed, 18 passed in 1.54s
    FAILED test_covers_edges_and_tz[now-0500]
    FAILED test_covers_edges_and_tz[start-2025]
    FAILED test_covers_edges_and_tz[start-after-now]
    FAILED test_covers_tz_missing_not_checked
    FAILED test_git_failure_not_checked[missing-ref]
    FAILED test_git_failure_not_checked[no-git-on-path]
    FAILED test_holidays_unreadable_not_checked[json]
    FAILED test_holidays_unreadable_not_checked[oserror]
    FAILED test_no_dated_file_not_checked[no-journal]
    FAILED test_no_dated_file_not_checked[readme-only]
    FAILED test_single_branch_ref_not_checked
  OK (expected test_git_failure_not_checked[missing-ref], test_git_failure_not_checked[no-git-on-path]); restored: True
== M7 (scripts/recap_check.py): candidates from covers[0]
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-516tqh63
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-3ohnjwgn
  exit 1; collected 29 (= BASE); 9 failed, 20 passed in 1.61s
    FAILED test_covers_edges_and_tz[now-0459]
    FAILED test_dst_due_0930_utc
    FAILED test_due_boundary[10:29:59]
    FAILED test_due_boundary[10:30:00]
    FAILED test_early_close_day_is_due
    FAILED test_holiday_file_is_extra
    FAILED test_real_addendum_2026_11_25
    FAILED test_single_branch_ref_not_checked
    FAILED test_twelve_recaps_none_absent
  OK (expected test_twelve_recaps_none_absent); restored: True
== M8 (scripts/recap_check.py): candidates to covers[1]
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-z_9mvn5c
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-_msptokm
  exit 1; collected 29 (= BASE); 6 failed, 23 passed in 1.52s
    FAILED test_due_boundary[10:29:59]
    FAILED test_due_boundary[10:30:00]
    FAILED test_holiday_file_is_extra
    FAILED test_real_addendum_2026_11_25
    FAILED test_single_branch_ref_not_checked
    FAILED test_twelve_recaps_none_absent
  OK (expected test_twelve_recaps_none_absent); restored: True
== M9 (scripts/recap_check.py): due check dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-s239ytwk
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-uyjikl9b
  exit 1; collected 29 (= BASE); 3 failed, 26 passed in 1.50s
    FAILED test_dst_due_0930_utc
    FAILED test_due_boundary[10:29:59]
    FAILED test_real_addendum_2026_11_25
  OK (expected test_due_boundary[10:29:59], test_real_addendum_2026_11_25); restored: True
== M10 (scripts/recap_check.py): .search for .fullmatch
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-yj_ob2ab
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-wbau74qx
  exit 1; collected 29 (= BASE); 1 failed, 28 passed in 1.42s
    FAILED test_parse_listing_names
  OK (expected test_parse_listing_names); restored: True
== M11 (scripts/recap_check.py): prefix/no-slash check dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-gjarv3s_
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-rual0gg7
  exit 1; collected 29 (= BASE); 1 failed, 28 passed in 1.35s
    FAILED test_parse_listing_names
  OK (expected test_parse_listing_names); restored: True
== M12 (scripts/recap_check.py): start < lo dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-revwmrrl
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-_rhgaq4q
  exit 1; collected 29 (= BASE); 1 failed, 28 passed in 1.49s
    FAILED test_covers_edges_and_tz[start-2025]
  OK (expected test_covers_edges_and_tz[start-2025]); restored: True
== M13 (scripts/recap_check.py): et_now > hi dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-6fdrz8bg
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-cnht3k2t
  exit 1; collected 29 (= BASE); 1 failed, 28 passed in 1.51s
    FAILED test_covers_edges_and_tz[now-0500]
  OK (expected test_covers_edges_and_tz[now-0500]); restored: True
== M14 (scripts/recap_check.py): strftime("%a") under a non-English locale
  not run: no non-English locale installed (locale -a: C, C.utf8, POSIX)
== M15 (scripts/recap_check.py): absent = due set
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-ddh5govt
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-129-r1-qn3_hh8g/pyc/pyc-10dp9ns2
  exit 1; collected 29 (= BASE); 10 failed, 19 passed in 1.48s
    FAILED test_covers_edges_and_tz[now-0459]
    FAILED test_dst_due_0930_utc
    FAILED test_due_boundary[10:29:59]
    FAILED test_due_boundary[10:30:00]
    FAILED test_early_close_day_is_due
    FAILED test_holiday_file_is_extra
    FAILED test_parse_listing_names
    FAILED test_real_addendum_2026_11_25
    FAILED test_single_branch_ref_not_checked
    FAILED test_twelve_recaps_none_absent
  OK (expected test_twelve_recaps_none_absent); restored: True
ROWS 15 OK 14 DEVIATION 0 NOT RUN 1
runner exit 0
```
Mutant rows: 15

| Mutant | Edit (scripts/recap_check.py) | Expected (04) | Failed vs BASE (named test among them) | Result |
|---|---|---|---|---|
| M1 | `business_days(..., None)` (Mon-Fri) | T1 | 7 incl. `test_twelve_recaps_none_absent` | killed |
| M2 | candidates = calendar days | T1 | 10 incl. T1 | killed |
| M3 | `early_closes` added to closed days | T2 | 7 incl. `test_early_close_day_is_due` | killed |
| M4 | `tz = timezone(timedelta(hours=-5))` | T5 | `test_dst_due_0930_utc`, `test_covers_tz_missing_not_checked` | killed |
| M5 | `now > due` in expected | T3 at 10:30:00 | `test_due_boundary[10:30:00]` only | killed |
| M6 | NotChecked prints `RECAP ABSENT: none`, exit 0 | T8 | 11 incl. both T8 legs | killed |
| M7 | candidates from covers[0] | T1 | 9 incl. T1 | killed |
| M8 | candidates to covers[1] | T1 | 6 incl. T1 | killed |
| M9 | due check dropped (`expected = list(candidates)`) | T3 10:29:59, T4 | `[10:29:59]`, T4, T5 | killed |
| M10 | `NAME.search` for `.fullmatch` | T7 | `test_parse_listing_names` | killed |
| M11 | prefix/no-slash check dropped (basename of any path) | T7 | `test_parse_listing_names` | killed |
| M12 | `start < lo` dropped | T11 start leg | `test_covers_edges_and_tz[start-2025]` | killed |
| M13 | `et_now > hi` dropped | T11 05:00 leg | `test_covers_edges_and_tz[now-0500]` | killed |
| M14 | `wd` uses `strftime("%a")` | T2 under a non-English locale | not run | not run (`locale -a`: C, C.utf8, POSIX; no non-English locale installed) |
| M15 | `absent = list(expected)` | T1 | 10 incl. T1 | killed |

Results:
- 14 of 15 rows are killed, and every one includes 04's named test. M14 is "not run" with its reason, which 04 allows. There are no survivors.
- BASE collected 29, and every row collected the same 29 ids.
- M5 fails only its boundary id, so T3 is the one test that holds `>=`.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: .claude/agents/a1-auditor.md, templates/daily-audit.md, new scripts/recap_check.py, tests/test_recap_check.py; no ccbot/realtest.py or TRIGGER file; config/holidays.json and ccbot/expiries.py only read)

## Deviations from plan
- T11's tz leg is a separate test, `test_covers_tz_missing_not_checked`, and T13's `Z` leg is `test_usage_z_suffix_same_as_offset`. They are not parametrize ids, because their bodies differ. Each asserts exactly the plan's leg. T13 also gains an `unparsable` leg (`--now yesterday`) and a `--ref=-x` leg (the explicit `-` check; `--ref -x` is refused by argparse itself). The Z test also pins `recap_status` raising `ValueError` on a naive `now`.
- The holidays read in `main` also catches `TypeError`, and it validates `covers`/`holidays` inside the same try. A malformed table (for example a non-string `covers` item) therefore becomes `config/holidays.json unreadable (<class>)` instead of a traceback. This is a fail-closed extension of 04's OSError/ValueError/KeyError list. Its `TypeError` leg has no test (T16 covers OSError and JSONDecodeError).
- With no dated file, the `<ref>`-named message (`no journal/recaps/<date>.md on <ref>`) is raised in `_check`. `recap_status` called directly with an empty set raises `NotChecked("no journal/recaps/<date>.md")`, which T10 pins too.
- The `(none due)` summary (expected 0, C4) is implemented but not reached by a fixture. With start = min(files) ≤ ET(now) it needs every candidate to be not yet due or a non-trading-day start, for example a single file dated today. It is a defined line, not a dead end. I3 may want a fixture.
- `report_lines`, `_parse_now` and `_check` are helper names 04 does not list (see Changes).
- HEAD moved 217bdf5 to 51a2114 during the build (other items' step commits). This was not caused by 129.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

Here `RULES BRANCH: none`. `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` (committed only, before this item's commit) prints `10 files changed, 322 insertions(+), 33 deletions(-)`: a1-auditor.md, i1/i2/i3 agents, run-item.md, check_pipeline.py and 4 templates, all from this branch's earlier items. This item adds RULE_PATH edits to .claude/agents/a1-auditor.md and templates/daily-audit.md, which the person approves in PR review (the PR body should quote the A1_RECAP bullet and the two template lines).

## Recurring issues checked (item 013)
I read logs/recurring-issues.md first. I checked every ESCALATED and OPEN entry (RI-001, RI-014, RI-016) and the GUARDED entries this item touches.
RI-001: ESCALATED, unchanged (every window has a measured count pinned by a test: 753 = 251 x3, monthly counts, 12 of 17, 5 of 5 weekdays; S1 measured 12 files before the build; the empty cases are named `not checked`, T10/T11)
RI-002: GUARDED, held (no input becomes a value: git, holidays, tz, covers and no-file failures each print only `not checked`, exit 1; naive `--now` exits 2; M6 killed by 11 ids)
RI-003: GUARDED, guardrail built (129): recap expectations come from config/holidays.json via `business_days` (M1/M2/M3 killed by T1/T2); probe entry dropped per 04 C1
RI-004: GUARDED, held (T2-T5 lines re-derived from `now >= due` and confirmed in the run; T4 file-present leg)
RI-005: GUARDED, held (03 self-check numbers re-run as T14/T15 and pass)
RI-006: GUARDED, held (expected == present + absent asserted in every status test; counts from pytest lines, `grep -c` and the runner's `ROWS 15`)
RI-007: GUARDED, held (Scope FULL; 05 written after 04's log line; no step skipped)
RI-008: GUARDED, held (C2 `Z` handled for 3.10; `python3.11 -m py_compile` exit 0)
RI-009: GUARDED, held (own mkdtemp dir, worktree inside it and removed, no git stash, edits placed by text)
RI-010: GUARDED, held (script, tests, template section and the T12 text pin all exist; not prose-only)
RI-012: GUARDED, held (fullmatch plus fromisoformat; substring negatives `x2026-11-26.md`, `.bak`, `2026-02-30.md`; M10 killed)
RI-014: OPEN, unchanged (ls-tree reads the tip tree only; single-branch clone gives `not checked`, T9)
RI-015: GUARDED, held (`True <pyc dir>` env line pasted for each BASE and mutant run)
RI-016: OPEN, unchanged (this runner checks sha256 against the build, a BASE row with exit 0 and the same 29 ids per row, and kills only by BASE-passing ids; the shared runner is item 124)
RI-011, RI-013: checked, not applicable (no branch diff, no realtest change).
