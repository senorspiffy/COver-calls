# 05 Build report - 136
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri

Build committed with the 05 build part as 64c0946 (item 053); mutants and both full-suite runs below ran after it (mutants at 64c0946).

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

## Test output (pasted, not summarized)
Every python command below set `PYTHONDONTWRITEBYTECODE=1` and a `PYTHONPYCACHEPREFIX` made by mkdtemp in the scratch dir on the command itself: `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/pyc-3ytbm5n3` for the first runs (edit check, py_compile, conjuncts first look), `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/pyc-qzgvzv9q` for the base suite, `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/pyc-e3basgoq` for the mutant runner, the build suite and every command after it.

Env check (item 107), same variables as the mutant runner call and the build suite:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/pyc-e3basgoq python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/pyc-e3basgoq
```

Step 1, item tests at 64c0946:
```
$ python3 -m pytest -q tests/test_recap_check.py
............................................                             [100%]
44 passed in 1.64s
exit 0
```
44 = 29 before + 15 new (4 span tests, 10 legs, 1 no-leak). Collected new ids: `test_span_starts_at_first_expected_weekend`, `test_span_starts_at_first_expected_holiday`, `test_span_sweep_november_2026`, `test_span_none_due`, `test_holidays_table_bad_not_checked[holiday-month-13|holiday-int|holidays-str|holidays-empty-str|holidays-null|no-holidays-key|covers-int|covers-3|covers-1|no-covers-key]`, `test_holidays_cache_not_altered`.

Feasibility (04 Guardrail tests), measured by the passing tests: T-sweep asserts `moved == 8` over the 27 starts 2026-11-01..11-27, every first date a weekday not in `holidays`, last 2026-11-27 (passes); the real table (29 holidays, 2 covers) passes validation: `test_twelve_recaps_none_absent` and `test_holidays_cache_not_altered` exit 0 with the 2 expected lines.

Step 2, py_compile (RI-008), and the leg exception types on 3.11 vs 3.13 (python3.11 has no pytest here, so the types were checked directly; script `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/exc.py`, printing for date.fromisoformat("2026-13-01"), date.fromisoformat(20261126), a 2-item unpack of [1, 2], of 3 dates, of 1 date, and a missing key):
```
$ python3.11 -m py_compile scripts/recap_check.py tests/test_recap_check.py
exit 0
$ python3.11 /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/exc.py
3.11.18 ValueError TypeError TypeError ValueError ValueError KeyError
$ python3 /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/exc.py
3.13.18 ValueError TypeError TypeError ValueError ValueError KeyError
```

Step 3, real output unchanged (04 Expected result). Base script (15b9a50 worktree) and build script on the local ref (not fetched by this run; ref at 40babdc), same --now:
```
$ (base 15b9a50) python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-12-01T12:00:00+00:00 --repo /home/claude/cover-calls
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 13 (2026-11-11..2026-11-30), present 12, absent 1
RECAP ABSENT: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC
RECAP NOT YET DUE: 2026-12-01 (Tue), due 2026-12-02 10:30 UTC, no file yet
exit 0
$ (build) python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-12-01T12:00:00+00:00 --repo /home/claude/cover-calls
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 13 (2026-11-11..2026-11-30), present 12, absent 1
RECAP ABSENT: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC
RECAP NOT YET DUE: 2026-12-01 (Tue), due 2026-12-02 10:30 UTC, no file yet
exit 0
```
Identical. (Information only: 2026-11-30 is reported absent at that --now; it is real recap-branch data, not a result of this change.)

Step 4, conjuncts (item 125), Compound checks targets from 04: the built `try` block of `_check` is L158-L165, the span line of `report_lines` is L112.
```
$ python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 158-165
_check/not@+10.1:drop not isinstance(table["holidays"], list)
NOT LISTED other-call 7
NOT LISTED subscript 3
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
exit 0
$ python3 scripts/conjuncts.py scripts/recap_check.py report_lines --lines 112-112
report_lines/test@+4.1:negate exp
NOT LISTED other-call 2
NOT LISTED subscript 2
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 1
exit 0
```
NOT LISTED kinds with n > 0 (04: hand row or `none: <reason>`):
- `_check` other-call 7 (`load_holidays`, 2 x `fromisoformat`, `isinstance`, `TypeError`, `NotChecked`, `type`): `fromisoformat` (holidays) by M136-2, `isinstance`/`TypeError` by M136-3, `fromisoformat` (covers) by M136-5; `load_holidays`: none: a failure there is the existing `test_holidays_unreadable_not_checked[oserror, json]`; `NotChecked`/`type`: none: unchanged lines, pinned by every leg's whole-line assert.
- `_check` subscript 3 (`table["covers"]`, 2 x `table["holidays"]`): none: a key change raises KeyError, pinned by `no-covers-key` / `no-holidays-key`.
- `report_lines` other-call 2 (2 x `isoformat`): none: dropping either changes the span text, pinned by the whole-output asserts of T-weekend, T-holiday-first and `test_twelve_recaps_none_absent`.
- `report_lines` subscript 2 (`exp[0]`, `exp[-1]`) and int-constant 2 (`0`, `1` of `-1`): `exp[0]` by M136-1 and M136-E1; `exp[-1]` and the constants: none: unchanged from 129, and the last date is pinned by T-sweep (`last == 2026-11-27` for every start) and T-weekend (`..2026-11-27`), where `exp[0] != exp[-1]`.

Step 5, mutants. Ran at 64c0946 (the build plus this 05's build part, item 053/124) with `scripts/mutants.py` from that commit (`git diff --stat 64c0946 -- scripts/mutants.py` printed nothing) and rows.json written from 04's table (/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/rows.json, 9 rows; each anchor counted once in the built file: 1 each). M136-E1 and M136-E2 are run as rows so their survival is measured, not assumed. Whole output, with the runner's exit code appended:
```
$ python3 scripts/mutants.py --ref 64c0946 --rows /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/rows.json --paths tests/test_recap_check.py --scratch /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs
REF 64c0946 = 64c0946021b32166593f53b6f3c7fdb0bd116fb3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 64c0946021b3:pyproject.toml
FILE scripts/recap_check.py sha256 977ed6121afb25645a46d3a13c512276cb3b594421d94d48bb80fa3156e2c03a == 64c0946021b3:scripts/recap_check.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 64c0946021b3:tests/conftest.py
FILE tests/test_recap_check.py sha256 fb97444103c224def45b49e462a7ff626ede1d7aa463e78454609bb74570efc7 == 64c0946021b3:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-base-o5oqj7pq
BASE exit 0 | 44 ids | 64c0946021b3 | 44 passed, 0 skipped
M136-1 KILLED | 3 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-0-ropu81og
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-2 KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-1-peea420b
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-3 KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-2-i9zemjr6
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-4 KILLED | 22 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-3-2m2kh2_6
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-5 KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-4-16f3nr6m
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-1]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-3]
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-6 KILLED | 26 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-5-1tdx04uc
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0500]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-2025]
    FAILED tests.test_recap_check::test_covers_edges_and_tz[start-after-now]
    FAILED tests.test_recap_check::test_dst_due_0930_utc
    FAILED tests.test_recap_check::test_due_boundary[10:29:59]
    FAILED tests.test_recap_check::test_due_boundary[10:30:00]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_git_failure_not_checked[missing-ref]
    FAILED tests.test_recap_check::test_git_failure_not_checked[no-git-on-path]
    FAILED tests.test_recap_check::test_holiday_file_is_extra
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[no-journal]
    FAILED tests.test_recap_check::test_no_dated_file_not_checked[readme-only]
    FAILED tests.test_recap_check::test_parse_listing_names
    FAILED tests.test_recap_check::test_real_addendum_2026_11_25
    FAILED tests.test_recap_check::test_single_branch_ref_not_checked
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
    FAILED tests.test_recap_check::test_usage_z_suffix_same_as_offset
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-7 KILLED | 8 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-6-u8l0kojq
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-E1 SURVIVED | 0 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-7-khcdcu9m
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-E2 SURVIVED | 0 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/runs/tmprhn1iye1/pyc-8-zj082glk
RESTORED scripts/recap_check.py sha256 977ed6121afb
ROWS 9
exit 0
```

Mutant base: 44 ids at 64c0946021b3
Mutant rows: 9

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| M136-1 | M136-1 | span `exp[0]` -> `r['start']` | KILLED | test_span_starts_at_first_expected_holiday, test_span_starts_at_first_expected_weekend, test_span_sweep_november_2026 |
| M136-2 | M136-2 | `hol = list(table["holidays"])`, no parse | KILLED | test_holidays_table_bad_not_checked[holiday-int], [holiday-month-13] |
| M136-3 | M136-3 | `isinstance` check (2 lines) removed | KILLED | test_holidays_table_bad_not_checked[holidays-empty-str], [holidays-str] |
| M136-4 | M136-4 | `table["holidays"] = hol`, then pass `table` | KILLED | 22 ids incl. test_holidays_cache_not_altered (list in the runner output) |
| M136-5 | M136-5 | covers back to `[date.fromisoformat(x) for x in table["covers"]]` | KILLED | test_holidays_table_bad_not_checked[covers-1], [covers-3] |
| _check/not@+10.1:drop | M136-6 | `if not isinstance(...)` -> `if isinstance(...)` | KILLED | 26 ids incl. test_twelve_recaps_none_absent (list in the runner output) |
| report_lines/test@+4.1:negate | M136-7 | span IfExp `if exp` -> `if not exp` | KILLED | 8 ids incl. test_span_starts_at_first_expected_weekend, test_span_none_due |
| M136-E1 | M136-E1 | `exp[0]` -> `r['candidates'][0]` | SURVIVED | none (EQUIVALENT: `exp` is a prefix of `candidates`, 03 S6) |
| M136-E2 | M136-E2 | pass `table` instead of `{**table, "holidays": hol}` | SURVIVED | none (EQUIVALENT on YYYY-MM-DD data: the same 29 dates are excluded either way, 03 step 6) |

Every row predicted to be KILLED is KILLED and both EQUIVALENT rows survive. Each kill set contains the ids 04 named, with one exception (Deviation 1): M136-3 does not fail `[holidays-null]`. M136-4, M136-6 and M136-7 fail more ids than 04 named. For M136-4 this is because, once the cached table holds `date` objects, every later `_check` in the same process raises TypeError (`fromisoformat(date)`) and reports `not checked`. That is the silent cache leak 04 Extra research 1 describes, seen here as a loud failure.

Conjuncts --check against this 05:
```
$ python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 158-165 --check work/136/05-build-report.md
_check/not@+10.1:drop not isinstance(table["holidays"], list)
NOT LISTED other-call 7
NOT LISTED subscript 3
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py scripts/recap_check.py report_lines --lines 112-112 --check work/136/05-build-report.md
report_lines/test@+4.1:negate exp
NOT LISTED other-call 2
NOT LISTED subscript 2
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
```

Step 6, full suite. Base at the parent 15b9a50 (scratch worktree `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-136-r1-l1bnjkri/base`): `1 failed, 1599 passed, 1 skipped in 245.57s (0:04:05)`. Build at 64c0946, run from the repo root: last line below. 1614 = 1599 + 15 new, same skipped count, and no new failure. In both runs the only failure is `test_repo_pipeline_has_no_skipped_items`, on the pre-existing lines `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083` and `UNTRACKED CHANGE: ab4effa ...`. These are expected and not a defect of this build (item 071). The build run's check block differs from the base in two lines only (`diff` of the two blocks):
```
< E             AWAITING A1: 133
---
> E             AWAITING A1: none
12c12
< E             INCOMPLETE: 136 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
---
> E             INCOMPLETE: none
```
- `AWAITING A1: 133`: item 133's I3 committed in this checkout while the run was going on. It is not from this build.
- `INCOMPLETE: 136`: that suite ran at 64c0946, before this section and the I2 log line existed. This commit and the `--log` line close it.

Build check block (pasted from the build run):
```
$ python3 -m pytest -q    (build, 64c0946; the check block of the one failure, then the tail)
E             STUCK: none
E             AWAITING A1: 133
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 136 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
...
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1614 passed, 1 skipped in 239.74s (0:03:59)
```

Suite: 1 failed, 1614 passed, 1 skipped in 239.74s (0:03:59)

File count (item 012/123/128), run in the main checkout before the build commit 64c0946 (HEAD 15b9a50):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/recap_check.py
 M tests/test_recap_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
This run made both listed paths, and no other path is listed. The log field uses this `2`. I re-ran it at 02:01:18 UTC (HEAD 1627c5f157f2, after 64c0946 and the other items' commits 5b1fb10 and 1627c5f). It printed no path, `git exit 0` and `0`: the build is committed, and every later change is under work/. Across the item, `git diff --stat 15b9a50 64c0946 -- . ':!work' ':!logs'` lists scripts/recap_check.py and tests/test_recap_check.py (2 files). That matches 04 (`2 files planned`).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 15b9a50 64c0946 -- ccbot/ config/ data/` printed nothing; the item changes only scripts/recap_check.py and tests/test_recap_check.py, neither in TRIGGER)

## Scope notes (03 step 7)
- `expiries.scan_calendar` still reads the raw `holidays` strings. This item does not change it (R2 AGAINST 1, out of scope).
- `"holidays": []` is accepted by `_check`, because an empty list is a list. It is a named residual, guarded elsewhere by `test_holiday_table_matches_nyse` (`len == 29`).

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
Both suite runs printed `RULES BRANCH: none`.

1. 04's M136-3 row names `holidays-null` as a kill. Measured: it is not one. Without the `isinstance` check, `None` reaches `[date.fromisoformat(x) for x in None]`, which raises TypeError ("'NoneType' object is not iterable") inside the same `try`. The output is therefore the same `unreadable (TypeError)` line, and the leg passes. M136-3 is still KILLED, by `holidays-str` (its chars reach `fromisoformat("2")`, which gives ValueError, not TypeError) and `holidays-empty-str` (03 S9: exit 0). The `holidays-null` leg still pins the null case itself. I did not change the code or the tests, because the plan's code is right; only the predicted kill set was off by one id.
2. M136-E1 and M136-E2 ran as runner rows (SURVIVED) instead of only being listed. This adds evidence. They are not counted as survivors (EQUIVALENT, with reasons in the table).
3. Test layout: the 10 legs are a module list `BAD_LEGS`, with ids = leg names, plus a `_bad_table(leg)` helper. 04 gives the legs and edits but not the code shape.
4. Bytecode guard: the mkdtemp commands that made the scratch dir and the first pyc dir, and the two `python3 -` heredoc edit scripts (pathlib only, no repo import), ran without the variables. None was a mutant or probe run. Every test, py_compile, conjuncts, runner, suite and commit_step call set both variables. `find . -name '*.pyc' -not -path './.git/*' -newer work/136/04-build-plan.md` lists only `scripts/__pycache__/probe_guardrails.cpython-313.pyc`, dated 2026-11-30 23:56 UTC, before this run started (about 01:50 UTC on 12-01). It is git-ignored, and this run did not write it.
5. Other agents' commits landed on this branch during the run: 5b1fb10 (Item 134 I3) and 1627c5f (Item 133 A1). They touch only their own items' files. The mutant run and the build suite are pinned to 64c0946.

## Recurring issues checked (item 013)
I read logs/recurring-issues.md first. I checked this output against each open and ESCALATED entry:
- RI-001 (ESCALATED): checked. Both filters have measured counts that are pinned. T-sweep gives 27 starts with 8 moved, every first date a trading day. The real table gives 29/29 holidays and 2/2 covers parsed (exit 0 tests). The empty selector (`none due`) is pinned by `test_span_none_due`.
- RI-014 (OPEN): checked, not applicable. No git-reading code changed, and every new test fakes `_git`.
- RI-016 (OPEN): checked. The runner ran at 64c0946 with each file's sha256 equal to the commit (`FILE ... ==` lines), `CLEAN 0 lines`, `BASE exit 0 | 44 ids`, the same 44 ids in every row, and no `ANCHOR MISSING`, `STALE`, `IDS CHANGED` or `ERROR`.
- RI-017 (OPEN): checked. This 05 has no HTML comment, and logs/recurring-issues.md was not edited.
Guarded entries were also kept:
- RI-002: no value is filled. `""`/`null`/str holidays now give a named `not checked`, and the cache is pinned unaltered by T-noleak.
- RI-003: parent item; no new occurrence.
- RI-004/005: S1/S3/S4 were measured whole, with no mismatch.
- RI-006: `Mutant rows:`/`Mutant base:` were copied from the ROWS/BASE lines, and the file count comes from the git command.
- RI-008: python3.11 py_compile exit 0, with the same exception types on 3.11 and 3.13.
- RI-012: whole-output asserts only.
- RI-015: env line pasted.

RI-001: held (counts measured and pinned)
RI-003: no new occurrence
RI-014: not applicable
RI-016: held (runner at the build sha, BASE exit 0, ids unchanged)
RI-017: held (no structure edit to shared logs)
