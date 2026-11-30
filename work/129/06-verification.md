# 06 Verification - 129
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg

Build commit fdeaf6a on daily-fixes/2026-11-29. All runs are in my own worktree `wt` (`git worktree add --detach` at fdeaf6a) inside the scratch dir. Its 4 build files have the same sha256 as the main checkout (scripts/recap_check.py 33327d4c..., tests/test_recap_check.py 583d598c..., .claude/agents/a1-auditor.md 76e250a2..., templates/daily-audit.md 5f27be96...). `git diff --stat fdeaf6a HEAD -- scripts tests .claude templates` is empty: no later commit touches them. I did not run `git stash` or switch any checkout, and I did not touch the main checkout's files (I2's 128 and A1's 127 edits there are not mine). Probe edits were made only in `wt` and restored with `git checkout HEAD -- scripts/recap_check.py`. After that, `git status --short` in `wt` is empty and the sha256 matches again.

## I1 audit (plan vs research)
- Every 03 map step (1-7), every Missing-inputs row and every Self-check row has a Rule trace line in 04. I checked each against 03.
- Map step 6 (the `RI-003-129-holidays` probe) is DROPPED (C1) with two reasons: the orchestrator asked for proportionate scope, and the probe would also change `tests/test_probe_guardrails.py::test_shipped_probes_well_formed`. I checked that cost: L252 `assert len(pg.PROBES) == 10` and L253 pin the count. The guard the probe would give still exists: T1 plus M1/M2 run in every full suite. This is a scope cut by the orchestrator, not by the person, so 07 names it for A1 and the PR body.
- C2-C6 are I1 additions, each with a reason:
  - C2 cites the Python datetime docs on 3.10 `fromisoformat`.
  - C3 cites the git-ls-tree docs for `-z`, `--full-tree` and `-r`.
  - C4 defines 03's undefined "present" (expected == present + absent).
  - C5 gives 03's missing-input rows the tests 03 never planned.
  - C6 is the sys.path line.
  None is unsourced, and none changes a 03 rule. C4 refines it. T14-T16 are added from 03's own Self-check numbers.
- The 03 rules are kept: trading day = `business_days(..., holidays)` with early_closes never subtracted; due = 05:30 America/New_York on D+1; start = min(files); refuse outside `covers`; any failure gives only `not checked`.
- No 001 rule the person follows changes. Nothing changes in ccbot/ or config/ (`git show --stat fdeaf6a`: 4 build files plus 05 and its log line).

## I2 audit (build vs plan)
- Files 1 (scripts/recap_check.py), line by line against 04:
  - REPO + sys.path (C6), NY, WEEKDAYS, NAME and PREFIX are as planned. NotChecked is as planned.
  - parse_listing has the prefix, the no-`/` rule, fullmatch and fromisoformat.
  - due is `datetime.combine(d + 1, 05:30, tz)`.
  - recap_status: naive `now` raises ValueError. It raises NotChecked for no file, for start > ET(now) and for covers, with the exact 03 texts. It makes the one `business_days(start, et_now, table["holidays"])` call and never reads `early_closes`. It returns the C4 sets.
  - fmt_utc and wd take the weekday from the tuple, never strftime.
  - _git: OSError and a non-zero exit become NotChecked.
  - main: argparse; a `-` ref exits 2; the Z mapping; a naive `--now` exits 2 with the planned message.
  - The ls-tree command is exactly the C3 form.
  - Helpers that 04 does not name (`report_lines`, `_parse_now`, `_check`) only split main up. 05 names them.
  - Deviation: `TypeError` is also caught, and covers/holidays are validated inside the try. This fails closed. I probed the TypeError leg (P3 below): it gives `not checked`.
- Files 2: T1-T16 are present (29 ids). T11's tz leg and T13's Z leg are separate tests, and 05 says so. T7 has the in-text negatives the RI-012 / item 059 rule asks for: `x2026-11-26.md` (the pattern after a prefix), `2026-11-26.md.bak` (the pattern followed by more text), `2026-02-30.md` and `sub/`.
- Files 3/4: I extracted the a1 bullet and both template lines from 04 and compared them with the files. Result: `a1 bullet == plan text: True`, and both template lines are in the plan and in the file. They are placed between the planned anchors (T12 checks this too).
- Connectivity, re-done:
  - main → _check → ZoneInfo / load_holidays / _git ×2 / parse_listing / recap_status / report_lines → due / fmt_utc / wd. Every function is reached.
  - The script is called from the new a1 bullet, and its output goes to the new template section.
  - Every branch ends in a defined line. I ran the one branch with no fixture, `(none due)` (P1/P2 below): it prints a defined summary.
- Grep reasons in 05: L49 (`is not None and`) sends a name to OTHER and never to a date. L146 turns a naive `--now` into None and then exit 2. The 38 hits in ccbot/ were already there, and ccbot/ is unchanged. Both reasons are correct, and no default was added.
- Data-window edges (the hole check on the recap listing):
  - After the last file: missing days are reported. With `--now 2026-12-02T12:00:00+00:00` on the real ref, 11-30 and 12-01 are ABSENT and 12-02 is NOT YET DUE.
  - Interior gaps: T2 and T7.
  - Before the first file: nothing is reported, by design (03 R1 Q3 option 1, start = min(files)). If the earliest recap file were deleted, the window would shrink with no line. This is recorded for A1 in 07; it is not a defect against 03.
- Item 062 (simulator must call the bot's pickers): not applicable, no simulator or replay. Item 059 / RI-012: met (T7, killed M10 and X7).
## Tests re-run (output)
Worktree `wt` at fdeaf6a, Python 3.13 (pytest). Every run had `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX`. Env line: `True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-wdeI`.
```
$ python3 -m pytest -q -p no:cacheprovider -rs tests/test_recap_check.py
.............................                                            [100%]
29 passed in 1.90s
$ python3 -m pytest -q -p no:cacheprovider; echo "exit $?"
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1318 passed, 1 skipped in 219.88s (0:03:39)
exit 1
$ python3 -m pytest --collect-only -q -p no:cacheprovider | tail -1
1320 tests collected in 1.80s
$ python3 -m pytest -q -p no:cacheprovider -rs tests/test_safety.py tests/test_calendar.py | grep -i skip
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
$ python3 -m pytest -q -p no:cacheprovider tests/test_safety.py::test_every_py_compiles_on_oldest_python -v | tail -1
============================== 1 passed in 0.17s ===============================
```
- Same totals as 05 (1 failed, 1318 passed, 1 skipped; 1320 collected = 1291 + 29 new ids).
- The one failure is the known item-071 case. The asserted check_pipeline output in my run shows `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`, `I3 FAIL: 122`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `STASH: none`, `SKIPPED: none` and `129: in progress (FULL: next 06)`.
- The one skip is the offline exchange_calendars test, as before.
- Oldest-python compile (items 027, 032): the test ran and passed with python3.11 (`/usr/bin/python3.11`). python3.10 is not on PATH, so 3.10 itself was not compiled.

check_handoff (re-run by me):
```
$ python3 scripts/check_handoff.py 129; echo "exit $?"
sources count (unique URLs in 01-research.md): 3
fact-check rows: 61
totals line: 61 rows -> 48 as-is, 13 fixed, 0 removed
PASS
exit 0
```

RI-001 feasibility, re-run independently of the tests. I counted from config/holidays.json in plain Python, without pandas or `business_days`:
```
{2026: 251, 2027: 251, 2028: 251} 753 1096 29 5 ['2026-01-01', '2028-12-31']
12            # trading days 2026-11-11..11-27
```
These equal 03/04's cited numbers: 753 of 1,096; 251 ×3; 29 holidays; 5 early closes; 12 of 17. T14/T15 also pass in the suite. The a1 bullet cites no number.

Real branch (after `git fetch origin`), S1 re-measured: `40babdc`, the same 12 names as 05 (11-11..13, 16..20, 23..25, 27; no 11-26). `date -u` → Mon Nov 30 00:13:17 UTC 2026.
```
$ python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 12 (2026-11-11..2026-11-27), present 12, absent 0
RECAP ABSENT: none
exit 0
$ python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-12-02T12:00:00+00:00
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 14 (2026-11-11..2026-12-01), present 12, absent 2
RECAP ABSENT: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC
RECAP ABSENT: 2026-12-01 (Tue), due 2026-12-02 10:30 UTC
RECAP NOT YET DUE: 2026-12-02 (Wed), due 2026-12-03 10:30 UTC, no file yet
exit 0
```

BUG item, step 3: the fix and the guardrail are both in place, and the guardrail would have caught the original error. The original error was expecting recaps by calendar day, with weekend 11-21 and holiday 11-26 reported absent. I put that rule back in `wt` and ran it on the real ref at 2026-11-29T12:00Z, then restored the file with `git checkout HEAD -- scripts/recap_check.py`; the sha256 matched again.
```
== M2 (calendar days, the reports' original rule)
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 18 (2026-11-11..2026-11-28), present 12, absent 6
RECAP ABSENT: 2026-11-14 (Sat), due 2026-11-15 10:30 UTC
RECAP ABSENT: 2026-11-15 (Sun), due 2026-11-16 10:30 UTC
RECAP ABSENT: 2026-11-21 (Sat), due 2026-11-22 10:30 UTC
RECAP ABSENT: 2026-11-22 (Sun), due 2026-11-23 10:30 UTC
RECAP ABSENT: 2026-11-26 (Thu), due 2026-11-27 10:30 UTC
RECAP ABSENT: 2026-11-28 (Sat), due 2026-11-29 10:30 UTC
RECAP NOT YET DUE: 2026-11-29 (Sun), due 2026-11-30 10:30 UTC, no file yet
exit 0
E       assert (18 == 12)
1 failed in 1.20s        # tests/test_recap_check.py::test_twelve_recaps_none_absent
== M1 (Mon-Fri, holidays ignored)
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 13 (2026-11-11..2026-11-27), present 12, absent 1
RECAP ABSENT: 2026-11-26 (Thu), due 2026-11-27 10:30 UTC
exit 0
E       assert (13 == 12)
1 failed in 1.30s
```
On the same data the build prints `RECAP ABSENT: none`, and T1 fails on both wrong rules.

RI-002 step: this item removes no default, so there is none to put back. The closest case is M6 (a not-checked run printed as `RECAP ABSENT: none`, exit 0). It is killed by 11 ids (table below).

My own probes of untested branches (`python3 -I probe.py wt`, with `_git` and `load_holidays` faked in-process):
```
P1 (none due): single file today, before due
--now 2026-11-30T15:00:00+00:00: exit 0
  RECAP: R @abc1234: expected 0 (none due), present 0, absent 0
  RECAP ABSENT: none
  RECAP NOT YET DUE: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC, file present
P2 weekend-only file
--now 2026-11-29T15:00:00+00:00: exit 0
  RECAP: R @abc1234: expected 0 (none due), present 0, absent 0
  RECAP ABSENT: none
  RECAP EXTRA: 2026-11-28 (Sat)
P3 TypeError leg: covers [1, 2]
--now 2026-11-30T15:00:00+00:00: exit 1
  RECAP: not checked (config/holidays.json unreadable (TypeError))
P4 malformed holiday date in table
--now 2026-11-30T15:00:00+00:00: exit traceback ValueError: Month out of range in datetime string "2026-13-01"
```
- P1-P3 give the defined lines.
- P4: a malformed date inside `holidays` is not validated in `_check`. pandas raises inside `recap_status`, so the CLI ends in a traceback (non-zero exit) instead of `RECAP: not checked (...)`. It fails loud, never `none`, and test_holiday_table_matches_nyse pins the table. Minor; it goes to 07, not a FAIL.

## Tests re-run (round 1 mutants)
My own runner, `scratch/runner/mut.py`, run as `python3 -I runner/mut.py <wt> /home/claude/cover-calls <scratch>`. What it does:
- Before any row it checks the sha256 of all 4 build files in `wt` against the main checkout (RI-016).
- BASE must exit 0 with no failure.
- Each row asserts that its replaced text occurs exactly once, collects the ids (they must equal BASE's) and runs `tests/test_recap_check.py`.
- Each run gets `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX`, and prints its env line (RI-015).
- It counts a kill only for ids that pass in BASE, then restores the file and re-checks its sha256.
- M-rows repeat 05's mutants. X-rows are mine. M7, M8 and M14 were not re-run: M7/M8 are covered by 05, and M14 is not runnable (only C/C.utf8/POSIX locales). 05's own line is `ROWS 15 OK 14 DEVIATION 0 NOT RUN 1`.
```
files: worktree == main checkout build (fdeaf6a) for scripts/recap_check.py, tests/test_recap_check.py, .claude/agents/a1-auditor.md, templates/daily-audit.md
== BASE
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-ywy_l_el
  exit 0; collected 29; 29 passed in 6.07s
== M1 holidays=None
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-sct3emix
  exit 1; collected 29; 7 failed, 22 passed in 1.70s
  collected = BASE: True; killed by 7: test_due_boundary[10:29:59], test_due_boundary[10:30:00], test_early_close_day_is_due, test_holiday_file_is_extra, test_parse_listing_names, test_single_branch_ref_not_checked, test_twelve_recaps_none_absent
  KILLED (named test_twelve_recaps_none_absent); restored: True
== M2 calendar days
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-jvnh5fso
  exit 1; collected 29; 10 failed, 19 passed in 1.64s
  collected = BASE: True; killed by 10: test_covers_edges_and_tz[now-0459], test_dst_due_0930_utc, test_due_boundary[10:29:59], test_due_boundary[10:30:00], test_early_close_day_is_due, test_holiday_file_is_extra, test_parse_listing_names, test_real_addendum_2026_11_25, test_single_branch_ref_not_checked, test_twelve_recaps_none_absent
  KILLED (named test_twelve_recaps_none_absent); restored: True
== M3 early_closes closed
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-ztzv3hke
  exit 1; collected 29; 7 failed, 22 passed in 1.42s
  collected = BASE: True; killed by 7: test_due_boundary[10:29:59], test_due_boundary[10:30:00], test_early_close_day_is_due, test_holiday_file_is_extra, test_parse_listing_names, test_single_branch_ref_not_checked, test_twelve_recaps_none_absent
  KILLED (named test_early_close_day_is_due); restored: True
== M4 fixed UTC-5
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-c_zxhwi6
  exit 1; collected 29; 1 failed, 28 passed in 1.57s
  collected = BASE: True; killed by 1: test_dst_due_0930_utc
  KILLED (named test_dst_due_0930_utc); restored: True
== M5 > for >=
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-ndi9eain
  exit 1; collected 29; 1 failed, 28 passed in 1.53s
  collected = BASE: True; killed by 1: test_due_boundary[10:30:00]
  KILLED (named test_due_boundary[10:30:00]); restored: True
== M6 not checked -> none
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-djcf5icf
  exit 1; collected 29; 11 failed, 18 passed in 1.47s
  collected = BASE: True; killed by 11: test_covers_edges_and_tz[now-0500], test_covers_edges_and_tz[start-2025], test_covers_edges_and_tz[start-after-now], test_covers_tz_missing_not_checked, test_git_failure_not_checked[missing-ref], test_git_failure_not_checked[no-git-on-path], test_holidays_unreadable_not_checked[json], test_holidays_unreadable_not_checked[oserror], test_no_dated_file_not_checked[no-journal], test_no_dated_file_not_checked[readme-only], test_single_branch_ref_not_checked
  KILLED (named test_git_failure_not_checked[missing-ref]); restored: True
== M9 due check dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-i32k0lyu
  exit 1; collected 29; 3 failed, 26 passed in 1.76s
  collected = BASE: True; killed by 3: test_dst_due_0930_utc, test_due_boundary[10:29:59], test_real_addendum_2026_11_25
  KILLED (named test_real_addendum_2026_11_25); restored: True
== M10 search
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-7rgaq0r3
  exit 1; collected 29; 1 failed, 28 passed in 1.34s
  collected = BASE: True; killed by 1: test_parse_listing_names
  KILLED (named test_parse_listing_names); restored: True
== M11 no-slash dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-fx3a47ho
  exit 0; collected 29; 29 passed in 1.32s
  collected = BASE: True; killed by 0: 
  SURVIVED/DEVIATION (named test_parse_listing_names); restored: True
== M12 start<lo dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-l4soltf7
  exit 1; collected 29; 1 failed, 28 passed in 1.50s
  collected = BASE: True; killed by 1: test_covers_edges_and_tz[start-2025]
  KILLED (named test_covers_edges_and_tz[start-2025]); restored: True
== M13 et_now>hi dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-vqdtpoeg
  exit 1; collected 29; 1 failed, 28 passed in 1.52s
  collected = BASE: True; killed by 1: test_covers_edges_and_tz[now-0500]
  KILLED (named test_covers_edges_and_tz[now-0500]); restored: True
== M15 absent = expected
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-04ft_ro2
  exit 1; collected 29; 10 failed, 19 passed in 5.74s
  collected = BASE: True; killed by 10: test_covers_edges_and_tz[now-0459], test_dst_due_0930_utc, test_due_boundary[10:29:59], test_due_boundary[10:30:00], test_early_close_day_is_due, test_holiday_file_is_extra, test_parse_listing_names, test_real_addendum_2026_11_25, test_single_branch_ref_not_checked, test_twelve_recaps_none_absent
  KILLED (named test_twelve_recaps_none_absent); restored: True
== X1 start>et_now dropped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-mq845nzs
  exit 1; collected 29; 1 failed, 28 passed in 1.35s
  collected = BASE: True; killed by 1: test_covers_edges_and_tz[start-after-now]
  KILLED (named test_covers_edges_and_tz[start-after-now]); restored: True
== X2 none always printed
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-o43l771m
  exit 1; collected 29; 2 failed, 27 passed in 5.41s
  collected = BASE: True; killed by 2: test_covers_edges_and_tz[now-0459], test_early_close_day_is_due
  KILLED (named test_early_close_day_is_due); restored: True
== X3 Z not mapped
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-vh52fqzr
  exit 0; collected 29; 29 passed in 1.48s
  collected = BASE: True; killed by 0: 
  SURVIVED/DEVIATION (named test_usage_z_suffix_same_as_offset); restored: True
== X4 dash ref allowed
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-o0qbyjmi
  exit 1; collected 29; 1 failed, 28 passed in 1.48s
  collected = BASE: True; killed by 1: test_usage_errors[ref-eq-dash]
  KILLED (named test_usage_errors[ref-eq-dash]); restored: True
== X5 extra = []
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-1kw62lw4
  exit 1; collected 29; 1 failed, 28 passed in 1.54s
  collected = BASE: True; killed by 1: test_holiday_file_is_extra
  KILLED (named test_holiday_file_is_extra); restored: True
== X6 not_yet_due = []
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-i5yu5yr1
  exit 1; collected 29; 2 failed, 27 passed in 1.75s
  collected = BASE: True; killed by 2: test_due_boundary[10:29:59], test_real_addendum_2026_11_25
  KILLED (named test_real_addendum_2026_11_25); restored: True
== X7 ls-tree no prefix filter
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-129-r1-p2e9cuwg/pyc-ewpylmrs
  exit 1; collected 29; 1 failed, 28 passed in 1.52s
  collected = BASE: True; killed by 1: test_parse_listing_names
  KILLED (named test_parse_listing_names); restored: True
ROWS 19 KILLED 17 OTHER 2
```

Mutant rows: 19

| Mutant | Edit (scripts/recap_check.py) | Expected (04, or mine) | Failed vs BASE | Result |
|---|---|---|---|---|
| M1 | `business_days(start, et_now, None)` | T1 | 7, incl. `test_twelve_recaps_none_absent` (same 7 as 05) | killed |
| M2 | candidates = calendar days | T1 | 10, incl. T1 (same 10 as 05) | killed |
| M3 | early_closes added to holidays | T2 | 7, incl. `test_early_close_day_is_due` | killed |
| M4 | `tz = timezone(timedelta(hours=-5))` (ZoneInfo still called) | T5 | `test_dst_due_0930_utc` only (05's M4 also failed the tz-missing test, because 05 removed the ZoneInfo call) | killed |
| M5 | `now > due` in expected | T3 10:30:00 | `test_due_boundary[10:30:00]` only | killed |
| M6 | NotChecked → `RECAP ABSENT: none`, return 0 | T8 | 11, incl. both T8 legs | killed |
| M9 | `expected = list(candidates)` | T3 10:29:59, T4 | 3: `[10:29:59]`, T4, T5 | killed |
| M10 | `NAME.search` for `.fullmatch` | T7 | `test_parse_listing_names` | killed |
| M11 | only the `"/" not in rest` test dropped (prefix kept) | T7 | none | equivalent: `NAME` contains no `/`, so `fullmatch` already refuses `sub/2026-11-26.md` (`re.fullmatch` → None). 05's M11 dropped both the prefix and no-slash checks and was killed; my X7 matches it and is killed |
| M12 | `start < lo` dropped | T11 start-2025 | `[start-2025]` | killed |
| M13 | `et_now > hi` dropped | T11 now-0500 | `[now-0500]` | killed |
| M15 | `"absent": list(expected)` | T1 | 10, incl. T1 | killed |
| X1 | `start > et_now` check dropped (mine) | T11 start-after-now | `[start-after-now]` | killed |
| X2 | `RECAP ABSENT: none` always printed (mine) | T2 | T2, `[now-0459]` | killed |
| X3 | `Z` → `+00:00` mapping dropped (mine) | Z test | none | equivalent on every interpreter here: Python 3.11+ `fromisoformat` accepts `Z` (`python3.11 -c ...` → `2026-11-29 12:00:00+00:00`). Only 3.10 needs C2, and python3.10 is not on PATH (python3.11 has no pytest). C2 is in the code but pinned by no test that can fail here → 07 |
| X4 | `--ref` dash check dropped (mine) | T13 ref-eq-dash | `[ref-eq-dash]` | killed |
| X5 | `"extra": []` (mine) | T6 | `test_holiday_file_is_extra` | killed |
| X6 | `"not_yet_due": []` (mine) | T3, T4 | `[10:29:59]`, T4 | killed |
| X7 | prefix check dropped, basename of any path (mine; = 05 M11) | T7 | `test_parse_listing_names` | killed |

Results:
- 17 of 19 rows are killed, each by its named test.
- The 2 survivors are equivalent mutants, and the reason is shown for each: M11 because of the regex, X3 because of the interpreter version. Neither is a gap in the behaviour the tests run.
- BASE collected 29, and every row collected the same 29 ids.

## Real-data effect (diff_reports output, pasted)
not required (`git show --stat fdeaf6a`: .claude/agents/a1-auditor.md, scripts/recap_check.py, templates/daily-audit.md, tests/test_recap_check.py, work/129/05-build-report.md, logs/implementation/2026-11-30.md. No TRIGGER or TRIGGER_DIRS file changes: config/holidays.json and ccbot/expiries.py are only read, and `git diff --stat fdeaf6a^ fdeaf6a -- ccbot config data` is empty)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-002, RI-003, RI-004, RI-005, RI-006, RI-007, RI-008, RI-009, RI-010, RI-012, RI-014, RI-015, RI-016
- RI-001 (ESCALATED): I re-counted every window myself, not from the tests: 753 of 1,096 days, 251 ×3, 12 of 17, 29/5 table rows. S1 re-measured: 12 files at 40babdc. The empty cases give `not checked` (T10, T11, P2 gives a defined `none due`).
- RI-002 (GUARDED): no value is defaulted. M6 is killed by 11 ids. P3 gives not checked. P4 (bad holiday date) ends in a traceback, which is loud and never `none` → 07.
- RI-003 (GUARDED, this item's occurrence 2): the calendar-day and Mon-Fri rules put back on the real ref list 11-21/11-26 (M2) and 11-26 (M1), and T1 fails on both. The daily probe is dropped (04 C1) → 07.
- RI-004/005: I re-derived T2-T5 from `now >= due`. Boundary 10:29:59 vs 10:30:00 (M5). DST 09:30 UTC (M4).
- RI-006: expected == present + absent is asserted in every status test. My mutant count is from my runner's ROWS line, and 05's ROWS 15 is quoted in prose.
- RI-007: Scope FULL, 01-05 present. 06 is written after 05's log line.
- RI-008: the oldest-python compile ran with 3.11 and passed. python3.10 is absent, so the 3.10-only C2 branch is unpinned (X3) → 07.
- RI-009: own mkdtemp dir, worktree inside it, no stash, main checkout untouched.
- RI-010: duty in script + test + template + T12 text pin. My check_pipeline line is below.
- RI-012 (GUARDED): T7 has in-text negatives (`x2026-...`, `.md.bak`, `2026-02-30`). M10 and X7 are killed.
- RI-014 (OPEN): ls-tree reads only the tip tree, and T9 shows a single-branch clone gives not checked. No shallow-depth dependence.
- RI-015 (GUARDED): the `True <pyc dir>` line is printed for BASE and every row.
- RI-016 (OPEN): my runner checks sha256 against the build and requires BASE exit 0, the same 29 ids on every row, and kills only by BASE-passing ids.
- RI-011 and RI-013: checked, not applicable (no branch diff, no realtest change).

## Pipeline line (step 2)
check_pipeline line: `129: awaiting A1 (FULL)`

## Sent back / sent to Audit
PASS, round 1. Sent to Audit: work/129/07-audit-task.md.
