# 06 Verification - 136
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza

Everything below ran in this dir: `wt` (detached worktree at the head 34eaf15, which holds the build 64c0946 and the full 05), `base` (detached worktree at the parent 15b9a50), `pyc-_88ouobz` (bytecode prefix, made by mkdtemp with `PYTHONDONTWRITEBYTECODE=1` set; an earlier `pyc-7mf4d7ig` was made by a command without the variable and was never used), `rows.json` (my own 15 rows: 04's 9 plus 6 of mine), `runs` (mutant runner scratch), `suite.txt`, `mutants.txt`. No test ran in /home/claude/cover-calls. There I only wrote this file and 07, ran `check_pipeline.py` and committed. No `git stash` was used. After the runs, `find` over both worktrees listed no `.pyc` and no `__pycache__`, and `git status --porcelain` in `wt` printed nothing.

## I1 audit (plan vs research)
- 04 keeps 03's map, steps 1-7, word for word where it matters: the span line, both docstring sentences, the order inside the `try` (covers unpack, then the list check, then the parse), the `{**table, "holidays": hol}` call, the unchanged except tuple and message, 03's 7 legs, T-noleak, T-none-due, M136-1..5, E1 and E2. I compared each one with 03's Implementation map by hand.
- The four plan changes C1-C4 are sourced, and none adds behaviour:
  - C1 (T-noleak compares the whole cached value) cites ccbot/tickers.py L74-L76 (a second, silent reader of the cache) and the functools docs.
  - C2 (legs `no-covers-key`, `covers-1`, `holidays-null`) closes 03's own Missing inputs rows that had no leg. It cites the Python assignment-statement reference.
  - C3 (M136-6, M136-7) comes from the compound-checks rule (scripts/conjuncts.py c3/c7).
  - C4 (`import re`) is needed by T-sweep.
- The 03 Not-adopted items (round-trip check, refusing `[]`, `scan_calendar`, new wording) are DROPPED with reasons in 04's Rule trace. 03's one removed claim (row 15) is not used.
- No unsourced addition.

## I2 audit (build vs plan)
`git diff 15b9a50 34eaf15 -- scripts/recap_check.py` (shown in full above my runs, 17 lines changed), compared with 04 Files 1 line by line:
- The module docstring sentence and the `report_lines` docstring sentence are 04's text.
- The span line is `span = f"{exp[0].isoformat()}..{exp[-1].isoformat()}" if exp else "none due"` (L112).
- `_check` try (L158-L165): `table = expiries.load_holidays()`; `_lo, _hi = (date.fromisoformat(x) for x in table["covers"])` (04 allows the `_lo, _hi` naming); `if not isinstance(table["holidays"], list): raise TypeError("holidays is not a list")`; `hol = [date.fromisoformat(x) for x in table["holidays"]]`. The except tuple `(OSError, ValueError, KeyError, TypeError)` and the message are unchanged.
- The call is `r = recap_status(files, now, {**table, "holidays": hol}, tz)`. Nothing in the file assigns into `table` (grep `table\[.*\] =` gives 0 hits).
- The `_check` docstring is 04's text.

tests/test_recap_check.py adds `import re`, `NOV30`, `SPAN` (04's regex), the 4 span tests, `_bad_table` plus `BAD_LEGS` (the 10 legs, with the edit and Name per leg exactly as in 04's table), `test_holidays_table_bad_not_checked` (code 1, whole one-line `out`) and `test_holidays_cache_not_altered` (`is before`, `== json.loads(file)`, all str). The expected lines are 03 S1 (6 lines), S3 (4 lines) and S4 (3 lines), and I checked them against 03's Self-check text. Existing tests are unchanged: the diff has only `+` lines in the test file apart from the context.

The 05 Deviations hold:
- Deviation 1 (M136-3 does not fail `[holidays-null]`): my runner shows the same. M136-3 fails only `[holidays-empty-str]` and `[holidays-str]`. The reason holds: `[... for x in None]` raises TypeError inside the same try.
- Deviations 2-5 are layout, process or information only, with no plan change.

Connectivity (re-done): `hol` is passed to `recap_status`. `_lo, _hi` exist only to force the 2-item unpack, and my row I3-b (unpack without the parse) is KILLED by `covers-int`, so the parse inside it is used. `_bad_table`/`BAD_LEGS` are used by the parametrized test, and `NOV30`/`SPAN` by the span tests. Every new branch ends in the `not checked` line or `none due`, each with a test. There are no TODOs.

Grep reasons in 05: re-run. `grep -rnE "<05 pattern>" ccbot/ | wc -l` gives `38`. In the two changed files there are 2 hits, L50 and L148, both lines that exist at 15b9a50. The `+` lines of the item diff have `0` hits. 05's reasons hold.

Real output unchanged (04 Expected result), re-run in my two worktrees, same command:
```
$ (base 15b9a50 / head 34eaf15, each) python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k --now 2026-12-01T12:00:00+00:00 --repo /home/claude/cover-calls
RECAP: origin/claude/project-thread-f64g3k @40babdc: expected 13 (2026-11-11..2026-11-30), present 12, absent 1
RECAP ABSENT: 2026-11-30 (Mon), due 2026-12-01 10:30 UTC
RECAP NOT YET DUE: 2026-12-01 (Tue), due 2026-12-02 10:30 UTC, no file yet
exit 0
```
The two outputs are byte-identical (printed one after the other; same lines as 05 step 3).

Scope notes (03 step 7): 05 has both lines (`scan_calendar` raw strings; `"holidays": []` accepted, guarded by `test_holiday_table_matches_nyse`).

Rule text (001): no rule the person follows changes. 04's grep for span wording in .claude/templates/journal is 0 hits, and the a1 recap rule says "paste the whole output". No request is needed.

Text matching (item 059, RI-012): the change classifies nothing by matching text. The reason is `type(e).__name__`, and the tests compare whole outputs. Not applicable.

Simulator (item 062): not applicable (no replay of the bot's pickers).

Data edges: the span rule's window edges are covered. T-sweep runs every start 11-01..11-27 (weekend and holiday starts, and the first day before any trading day), and T-none-due covers "after the last expected day" (0 expected). The existing `test_covers_edges_and_tz[start-2025, start-after-now]` covers the covers bounds. For the holidays list, the validation legs corrupt an interior entry (2026-11-26) only. My rows I3-d/I3-e (parse `[1:]` / `[:-1]`, i.e. drop the first or last holiday) SURVIVE in tests/test_recap_check.py. See Follow-ups. This is not a FAIL: 04 named no such leg, the list comprehension has no per-index branch, and a dropped holiday is loud, not silent (that day would be reported ABSENT).

## Tests re-run (output)
Env check (item 107), the same variables as on every command below:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/pyc-_88ouobz python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/pyc-_88ouobz
```

Item tests (wt, 34eaf15, 02:03 UTC):
```
$ python3 -m pytest -q -p no:cacheprovider tests/test_recap_check.py
............................................                             [100%]
44 passed in 5.81s
```

Full suite (wt, 34eaf15, 02:03:15-02:07:12 UTC), the tail:
```
$ python3 -m pytest -q -p no:cacheprovider -rs
...
E             INCOMPLETE: none
...
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
...
tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
1 failed, 1614 passed, 1 skipped in 235.39s (0:03:55)
exit 1
```
This is the same count as 05 (`1 failed, 1614 passed, 1 skipped`). The one failure is `test_repo_pipeline_has_no_skipped_items`, on the pre-existing branch lines `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083` and `UNTRACKED CHANGE: ab4effa`, the same as in 05's base and build runs. In my run the item line was `136: in progress (FULL: next 06)`, with `INCOMPLETE: none`. The only skip is exchange_calendars, so `test_every_py_compiles_on_oldest_python` ran (not skipped).

Oldest Python (RI-008): `which python3.10 python3.11` prints only `/usr/bin/python3.11`, so python3.10 is not on PATH and 3.10 coverage rests on 3.11 plus 03 row 12's sources.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir above> python3.11 -c 'import sys; print(sys.version.split()[0], sys.dont_write_bytecode, sys.pycache_prefix)'
3.11.18 True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/pyc-_88ouobz
$ python3.11 -m py_compile scripts/recap_check.py tests/test_recap_check.py
exit 0
```

check_handoff (item has 03), run in wt:
```
$ python3 scripts/check_handoff.py 136
sources count (unique URLs in 01-research.md): 4
fact-check rows: 52
totals line: 52 rows -> 44 as-is, 7 fixed, 1 removed
PASS
exit 0
```

Conjuncts (item 125), both Compound checks targets in 04, `--check` on 05 (run in wt):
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
L158-L165 is the built try block and L112 is the span line (`sed -n` checked). The `--check` on this 06 is pasted below the mutant table.

Mutants. I ran them at 34eaf15 (holds the build 64c0946 and the full 05; `scripts/recap_check.py` sha256 `977ed6121afb...` is the same as at 64c0946, where I2 ran), with `scripts/mutants.py` from that commit and my own rows.json. That file has 04's 9 rows (M136-1..7, E1, E2), written by me with the same anchors, plus 6 of mine:
- I3-a: span `exp[-1]` → `exp[0]`.
- I3-b: covers unpack without the parse.
- I3-c: list check widened to `(list, str)`.
- I3-d / I3-e: holidays parse `[1:]` / `[:-1]`.
- I3-f: `TypeError` dropped from the except tuple.

Whole output, with the exit code appended:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/pyc-_88ouobz python3 scripts/mutants.py --ref 34eaf15 --rows /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/rows.json --paths tests/test_recap_check.py --scratch /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs
REF 34eaf15 = 34eaf15e7e1470953219f369500e78fc9b837e06
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 34eaf15e7e14:pyproject.toml
FILE scripts/recap_check.py sha256 977ed6121afb25645a46d3a13c512276cb3b594421d94d48bb80fa3156e2c03a == 34eaf15e7e14:scripts/recap_check.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 34eaf15e7e14:tests/conftest.py
FILE tests/test_recap_check.py sha256 fb97444103c224def45b49e462a7ff626ede1d7aa463e78454609bb74570efc7 == 34eaf15e7e14:tests/test_recap_check.py
CLEAN 0 lines
SELECT tests/test_recap_check.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-base-uhh17uok
BASE exit 0 | 44 ids | 34eaf15e7e14 | 44 passed, 0 skipped
M136-1 KILLED | 3 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-0-526eyiiq
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-2 KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-1-jidrdi2f
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-month-13]
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-3 KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-2-sr_ssxzi
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-4 KILLED | 22 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-3-zo73ypw7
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
M136-5 KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-4-4kv_angn
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-1]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-3]
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-6 KILLED | 26 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-5-ibp4ej_a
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
M136-7 KILLED | 8 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-6-08o18u8_
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_span_none_due
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_holiday
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-E1 SURVIVED | 0 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-7-lzg8zgwl
RESTORED scripts/recap_check.py sha256 977ed6121afb
M136-E2 SURVIVED | 0 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-8-pvylf8x6
RESTORED scripts/recap_check.py sha256 977ed6121afb
I3-a KILLED | 6 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-9-pbryedyf
    FAILED tests.test_recap_check::test_covers_edges_and_tz[now-0459]
    FAILED tests.test_recap_check::test_early_close_day_is_due
    FAILED tests.test_recap_check::test_holidays_cache_not_altered
    FAILED tests.test_recap_check::test_span_starts_at_first_expected_weekend
    FAILED tests.test_recap_check::test_span_sweep_november_2026
    FAILED tests.test_recap_check::test_twelve_recaps_none_absent
RESTORED scripts/recap_check.py sha256 977ed6121afb
I3-b KILLED | 1 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-10-niyg8scz
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-int]
RESTORED scripts/recap_check.py sha256 977ed6121afb
I3-c KILLED | 2 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-11-twkxsyrr
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
RESTORED scripts/recap_check.py sha256 977ed6121afb
I3-d SURVIVED | 0 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-12-z94qkxn6
RESTORED scripts/recap_check.py sha256 977ed6121afb
I3-e SURVIVED | 0 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-13-n_joi4g1
RESTORED scripts/recap_check.py sha256 977ed6121afb
I3-f KILLED | 5 failed of 44 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-136-r1-02ny8gza/runs/tmpgrdlod1s/pyc-14-8dypnlif
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[covers-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holiday-int]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-empty-str]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-null]
    FAILED tests.test_recap_check::test_holidays_table_bad_not_checked[holidays-str]
RESTORED scripts/recap_check.py sha256 977ed6121afb
ROWS 15
exit 0
```

Mutant base: 44 ids at 34eaf15e7e14
Mutant rows: 15

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| M136-1 | M136-1 | span `exp[0]` -> `r['start']` | KILLED | the 3 span tests (weekend, holiday, sweep) |
| M136-2 | M136-2 | `hol = list(table["holidays"])` | KILLED | [holiday-int], [holiday-month-13] |
| M136-3 | M136-3 | list check removed | KILLED | [holidays-empty-str], [holidays-str] |
| M136-4 | M136-4 | `table["holidays"] = hol`, pass `table` | KILLED | 22 ids incl. test_holidays_cache_not_altered |
| M136-5 | M136-5 | covers back to a list comprehension | KILLED | [covers-1], [covers-3] |
| _check/not@+10.1:drop | M136-6 | `if not isinstance` -> `if isinstance` | KILLED | 26 ids incl. test_twelve_recaps_none_absent |
| report_lines/test@+4.1:negate | M136-7 | span `if exp` -> `if not exp` | KILLED | 8 ids incl. test_span_none_due, test_span_starts_at_first_expected_weekend |
| M136-E1 | M136-E1 | `exp[0]` -> `r['candidates'][0]` | SURVIVED | none (EQUIVALENT: exp is a prefix of candidates, 03 S6) |
| M136-E2 | M136-E2 | pass `table` (raw strings) | SURVIVED | none (EQUIVALENT on YYYY-MM-DD data, 03 step 6) |
| I3-a | I3-a | span `exp[-1]` -> `exp[0]` | KILLED | 6 ids incl. test_span_starts_at_first_expected_weekend, test_span_sweep_november_2026 |
| I3-b | I3-b | `_lo, _hi = table["covers"]` (no parse) | KILLED | [covers-int] |
| I3-c | I3-c | `isinstance(..., (list, str))` | KILLED | [holidays-empty-str], [holidays-str] |
| I3-d | I3-d | parse `table["holidays"][1:]` | SURVIVED | none (follow-up: no leg corrupts or needs the first holiday) |
| I3-e | I3-e | parse `table["holidays"][:-1]` | SURVIVED | none (follow-up: no leg corrupts or needs the last holiday) |
| I3-f | I3-f | `TypeError` dropped from the except tuple | KILLED | [covers-int], [holiday-int], [holidays-empty-str], [holidays-null], [holidays-str] |

The 9 rows from 04 give the same outcome and the same failed sets as 05's runner at 64c0946. 05's line, quoted: "BASE exit 0 | 44 ids | 64c0946021b3 | 44 passed, 0 skipped", ROWS 9. Every 04-predicted KILLED row is KILLED, and E1/E2 survive as EQUIVALENT. My 6 extra rows: 4 KILLED, and 2 SURVIVED (I3-d, I3-e, list-edge rows, see Follow-ups).

Conjuncts `--check` on this 06 (run in wt at 34eaf15, `--check` given the absolute path of this file's working copy in the main checkout, read only):
```
$ python3 scripts/conjuncts.py scripts/recap_check.py _check --lines 158-165 --check /home/claude/cover-calls/work/136/06-verification.md
_check/not@+10.1:drop not isinstance(table["holidays"], list)
NOT LISTED other-call 7
NOT LISTED subscript 3
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py scripts/recap_check.py report_lines --lines 112-112 --check /home/claude/cover-calls/work/136/06-verification.md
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

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 15b9a50 34eaf15 -- . ':!work' ':!logs'`: scripts/recap_check.py | 17, tests/test_recap_check.py | 116; 2 files changed, 127 insertions(+), 6 deletions(-). Neither is in TRIGGER/TRIGGER_DIRS (scripts/check_pipeline.py L590-L593), and `git diff --stat 15b9a50 34eaf15 -- ccbot/ config/ data/ .claude templates` printed nothing.)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017, plus guarded RI-002, RI-003, RI-006, RI-008, RI-012, RI-015 (what was checked for each is listed below)
- RI-001 (ESCALATED): checked. The span selector count was re-run: T-sweep passes, with 27 starts, `moved == 8` and every first date a weekday that is not a holiday. Its empty case (`none due`) passes in T-none-due. The validation filter on the real table (29/29, 2/2) passes, because `test_twelve_recaps_none_absent` and `test_holidays_cache_not_altered` exit 0 in my item run. The numbers in 03/04 (27, 8, 29, 2) match the tests.
- RI-014 (OPEN): checked, not applicable. No git-reading code changed (`_git`, `ls-tree` untouched), and every new test fakes `_git`.
- RI-016 (OPEN): checked. My runner ran at 34eaf15, a commit holding the build and 05, with `FILE ... ==` sha256 lines for all 4 files, `CLEAN 0 lines`, `BASE exit 0 | 44 ids`, the same 44 ids in every row, and no STALE, IDS CHANGED, ANCHOR MISSING or ERROR.
- RI-017 (OPEN): checked. This 06 adds no HTML comment beyond the template's own, and no shared log's structure was edited. The log line is written only by `--log`.
- RI-002: no value is filled. `""`, `null` and str holidays are refused (M136-3 and I3-c KILLED), and the cache is unaltered (M136-4 KILLED). The residual `[]` is named in 05.
- RI-003: parent item. No new occurrence: the real output is unchanged.
- RI-006: `Mutant base:` and `Mutant rows:` are copied from my fenced BASE and ROWS lines. No hand totals.
- RI-008: python3.11 py_compile exit 0. python3.10 is not on PATH.
- RI-012: no text classification. The asserts compare whole outputs.
- RI-015: env line pasted. Every python command set both variables, and no `.pyc` is in either worktree.

## Pipeline line (step 2)
check_pipeline line: `136: awaiting A1 (FULL)` (run 02:10 UTC after this file, 07 and the `--log` line `02:09 | I3 | 136 | PASS | sent to audit: yes` were written; exit 1 only for the pre-existing branch lines I3 FAIL: 122, LOOP LIMIT: 122, RULE NOT SEEN: 083, UNTRACKED CHANGE: ab4effa; INCOMPLETE: none, SKIPPED: none, LOG TIME/LOG BATCH do not name 136, STASH: none)

## Sent back / sent to Audit
Sent to Audit (07-audit-task.md). Follow-ups (not blocking):
1. The holidays list edges: rows I3-d and I3-e (drop the first or last parsed holiday) survive tests/test_recap_check.py, because every bad-table leg corrupts 2026-11-26 only and no fixture spans 2026-01-01 or 2028-12-25. A leg that corrupts the first entry and one that corrupts the last entry (e.g. `holiday-first-month-13`, `holiday-last-month-13`) would pin "each holidays date is validated" at both ends. This is a small EFFICIENCY item if A1 agrees.
2. python3.10 is not on PATH in this container, so the 3.10 exception types rest on 03 row 12's sources and on 3.11.
