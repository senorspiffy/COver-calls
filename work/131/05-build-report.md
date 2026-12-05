# 05 Build report - 131
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s

Round 1. Built on 132's build commit 061b225 (an ancestor of HEAD: `git log --oneline -3` before editing printed `061b225 Item 132: 23:53 | I2 | 132 | ...` as HEAD). Build commit (code + 05 draft, MB_AGENT sentence): 93e14d9 (`93e14d9edf25380df596923e5514389d8ca26a32`), made with `scripts/commit_step.py` (0 own log lines). Every mutant, probe and test run below ran at that sha (worktrees in the scratch dir) or in the main checkout with the same three code files.

## Changes made (file: what changed)
- scripts/probe_guardrails.py: `JunitError` docstring now "The junit file is missing, cannot be parsed, or holds a `<testcase>` that names no test (no or empty `name`, no `classname` attribute; item 131)."; `read_junit` docstring adds "`classname=\"\"` is read as is (pytest writes it for a whole-file report)."; directly above the key line (04 C1): the item-131 comment, `if not tc.get("name") or tc.get("classname") is None:` and `raise JunitError(f"<testcase> names no test: {dict(tc.attrib)}")`; the key is now `key = (tc.attrib["classname"], tc.attrib["name"])`, so no default is left (RI-002). Nothing else changed.
- tests/test_probe_guardrails.py: `_NAMED` element constant; `test_read_junit_refuses_testcase_naming_no_test` (ids `no-attrs`, `no-classname`, `no-name`, `empty-name`; each body = named `tests.test_mod`/`test_f` element + one bad element; asserts `pytest.raises(pg.JunitError)` and the classify tuple `("ERROR (no junit result)", None)`) and `test_read_junit_reads_empty_classname` (exact dict and `junit_key("tests/test_x.py") == ("", "tests.test_x")`), directly after `test_classify_missing_or_bad_junit`.
- tests/test_mutants.py (on top of 132): `test_b3_base_exit_0_aborted_stops` and `test_b3r_row_exit_0_aborted_is_error` (`@NO_GIT`) directly after `test_b2_base_exit_1_with_0_failed_stops`, b3r pattern per 04 C5; in b2 (edits found by text): `why` for [exit] = `"no junit result"`, the measured comment now ends "read_junit refuses it (item 131), so BASE has no junit result", the docstring keeps the exit-1 clause and adds "[hook] is that shape; [exit] stops at the nameless testcase, item 131." EXIT_TEST and EXIT_HOOK unchanged; b3 uses `EXIT_TEST.replace("returncode=1", "returncode=0")`.
- scripts/mutants.py: not changed (04 Files 4).

File count (item 123), run in the main checkout before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/probe_guardrails.py
 M tests/test_mutants.py
 M tests/test_probe_guardrails.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
All 3 listed paths are this round's; the log field uses that printed `3`. The count was taken before the build commit 93e14d9, because the code is committed with the 05 draft before the mutant run (MB_AGENT sentence); after that commit the same listing prints no path (pasted under Deviations 6).

## Connectivity check
- [x] every new function/rule is used: the new refuse branch is in `read_junit`, which is called by `classify` (pg L150 area), `_baseline` (pg) and scripts/mutants.py BASE and row reads (04 lists L385-396, L451-457); each refusal reaches an existing output (`BASE ERROR (no junit result)`, `ERROR (no junit result)`, `n/a (no junit result)`). `_NAMED` is used by both new probe tests.
- [x] every input has a source, every output has a consumer: input = pytest's junit file (written by every runner); output = JunitError, caught by every caller (mutants.py L387-390/L453-456, classify, `_baseline`), shown in runner/probe lines read by 05/06 and A1.
- [x] every branch ends in a defined result: name missing/empty or classname missing -> JunitError -> named "no junit result" text and exit 2 (BASE) / 1 (row); `classname=""` -> read as is (known pass); otherwise unchanged.
- [x] no leftover TODOs or unused files: `grep -rn "TODO\|FIXME"` on the 3 changed files printed nothing; no new file outside work/131.

Missing-data policy grep (run before writing this file):
```
$ grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l
38
$ git diff --stat -- ccbot/
$ grep -nE "fillna|nan_to_num|or 0|else 0|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" scripts/probe_guardrails.py
82:     "anchor": "        tree = merge[0].split()[0] if conflicts is not None and merge[0].strip() else None",
```
No new or changed hit: ccbot/ is not touched (empty diff stat; 38 existing hits), and the one probe_guardrails.py hit is an existing probe anchor string (L82, unchanged). The change removes a default (`tc.get(..., "")`) rather than adding one. No dataclass field added (`git diff -U0 | grep -E '^\+.*(: float = |: int = )'` printed nothing). The new test `not tc.get("name") or tc.get("classname") is None` has no `>`/`<` comparison; an absent value refuses.

Feasibility (04 Guardrail tests: read rule "a `<testcase>` is read only if it has a non-empty `name` and a `classname` attribute"), measured numbers: repo suite junit at the build, `READ 1561` with no JunitError (0 refusals; Tests 6 below); 9.1.1 R2-a junit (Tests 5): 2 elements, 1 read (test_ok), 1 refused (the nameless one); the 4 refuse params and 1 known pass in the unmutated run: 5 passed.

## Test output (pasted, not summarized)
Rules branch (04 Tests): `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`, run before editing:
```
 .claude/agents/a1-auditor.md  |   3 +-
 .claude/agents/i1-reviewer.md |   2 +-
 .claude/agents/i2-builder.md  |   4 +-
 .claude/agents/i3-verifier.md |   2 +-
 .claude/commands/run-item.md  |   4 +-
 scripts/check_pipeline.py     | 524 +++++++++++++++++++++++++++++++++++++++---
 templates/build-plan.md       |   6 +
 templates/build-report.md     |   5 +
 templates/daily-audit.md      |   2 +
 templates/request.md          |   1 +
 templates/research-handoff.md |   1 +
 templates/verification.md     |   4 +
 12 files changed, 522 insertions(+), 36 deletions(-)
```

**Tests 1: full suite at the parent sha 061b225 (before editing)**
Run in a detached worktree of 061b225 inside the scratch dir (`git worktree add --detach <scratch>/base 061b225`), so no other item's uncommitted step file was read. Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-04q3c_e1 python3 -m pytest -q -p no:cacheprovider` (env line `True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-04q3c_e1`). Tail and the failing check_pipeline lines:
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             SKIPPED: none
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1552 passed, 1 skipped in 280.36s (0:04:40)
exit 1
```
Parent failing set: `tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items` only (I3 FAIL 122, LOOP LIMIT 122, UNTRACKED CHANGE ab4effa; none is item 131's).

**Tests 2: unmutated targeted run, then both files whole (main checkout, edits in place)**
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-04q3c_e1 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-04q3c_e1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=... python3 -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py tests/test_mutants.py -k "naming_no_test or empty_classname or test_b3 or test_b2_base" -rA
.........                                                                [100%]
==================================== PASSES ====================================
=========================== short test summary info ============================
PASSED tests/test_probe_guardrails.py::test_read_junit_refuses_testcase_naming_no_test[no-attrs]
PASSED tests/test_probe_guardrails.py::test_read_junit_refuses_testcase_naming_no_test[no-classname]
PASSED tests/test_probe_guardrails.py::test_read_junit_refuses_testcase_naming_no_test[no-name]
PASSED tests/test_probe_guardrails.py::test_read_junit_refuses_testcase_naming_no_test[empty-name]
PASSED tests/test_probe_guardrails.py::test_read_junit_reads_empty_classname
PASSED tests/test_mutants.py::test_b2_base_exit_1_with_0_failed_stops[exit]
PASSED tests/test_mutants.py::test_b2_base_exit_1_with_0_failed_stops[hook]
PASSED tests/test_mutants.py::test_b3_base_exit_0_aborted_stops
PASSED tests/test_mutants.py::test_b3r_row_exit_0_aborted_is_error
9 passed, 80 deselected in 12.21s
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=... python3 -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py tests/test_mutants.py
........................................................................ [ 80%]
.................                                                        [100%]
89 passed in 81.61s (0:01:21)
```
Derived `9 passed` (03 S8) matches. git was on PATH, so no `NO_GIT` skip (no `s` in either run).

**Tests 3: mutant run at the build commit 93e14d9**
Env check for the runner's own process (the runner gives each pytest child its own prefix and prints its `ENV` line):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-9vnjc9ho python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-9vnjc9ho
```
Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-9vnjc9ho python3 scripts/mutants.py --ref 93e14d9 --rows /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/rows.json --paths tests/test_probe_guardrails.py tests/test_mutants.py --scratch /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs`. rows.json holds the 11 rows of 04 Tests 3 (anchor counts at the build, each 1: printed `n0 anchor count 1` ... `p7 anchor count 1` by a count over the built files before the run). Whole output (the last line is the shell's `echo "exit $?"`):
```
REF 93e14d9 = 93e14d9edf25380df596923e5514389d8ca26a32
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 93e14d9edf25:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 93e14d9edf25:scripts/mutants.py
FILE scripts/probe_guardrails.py sha256 48c6bcdf59105ed948c7555293567853812ec970597e13e28591d8ef8dc17b22 == 93e14d9edf25:scripts/probe_guardrails.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 93e14d9edf25:tests/conftest.py
FILE tests/test_mutants.py sha256 56cbaf76143db28d51031808f23f2655c14a667e88e40fc5a558070fbd4b9a5f == 93e14d9edf25:tests/test_mutants.py
FILE tests/test_probe_guardrails.py sha256 9ad71373f9adb740996d7754a1d432e8c836a42ac95584a1e324ebf346b3ab82 == 93e14d9edf25:tests/test_probe_guardrails.py
CLEAN 0 lines
SELECT tests/test_probe_guardrails.py tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-base-j4nwak0o
BASE exit 0 | 89 ids | 93e14d9edf25 | 89 passed, 0 skipped
n0 KILLED | 7 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-0-u6m877cb
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-attrs]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n1 KILLED | 7 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-1-fpttstra
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-attrs]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n2 KILLED | 2 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-2-69wh0h0t
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n3 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-3-ew6owu0_
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n4 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-4-cx2iqdbn
    FAILED tests.test_probe_guardrails::test_read_junit_reads_empty_classname
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n5 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-5-_qa7n5a4
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n6 KILLED | 3 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-6-9bia_bo4
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n7 KILLED | 31 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-7-bjfk92_z
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_probe_guardrails::test_classify_missing_or_bad_junit
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_read_junit_reads_empty_classname
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n8 KILLED | 31 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-8-yrcflkba
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
    FAILED tests.test_probe_guardrails::test_classify_missing_or_bad_junit
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_read_junit_reads_empty_classname
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
u3 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-9-ov0eld6k
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
p7 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/runs/tmp719i_t2a/pyc-10-5i7gyuc1
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 11
exit 0
```

Compound checks (item 125), lister on the built `if` line (`grep -n` gives L137; `def read_junit` is L124):
```
$ python3 scripts/conjuncts.py scripts/probe_guardrails.py read_junit --lines 137-137
read_junit/or@+13.1:swap not tc.get("name") or tc.get("classname") is None
read_junit/opnd@+13.1:drop not tc.get("name")
read_junit/not@+13.1:drop not tc.get("name")
read_junit/opnd@+13.2:drop tc.get("classname") is None
read_junit/cmp@+13.1:is-not tc.get("classname") is None
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
exit 0
```
`--check` output: after the mutant table (run on this file once it held the table).

Mutant base: 89 ids at 93e14d9edf25
Mutant rows: 11

| Key or row | Runner id | Mutation (anchor -> replacement) | Result | Failed ids (fixture; how) |
|---|---|---|---|---|
| n0 | n0 | old reader restored: the `if`/`raise`/key lines -> `key = (tc.get("classname", ""), tc.get("name", ""))` | KILLED, 7 failed of 89 | 4 refuse params (no raise), b2[exit] (old exit-1 string), b3 (BASE exit 0), b3r (no ERROR row): the R2-a regression of the request, killed by named tests (Done) |
| n1 | n1 | `if False:` | KILLED, 7 failed of 89 | same 7 ids as n0; by crash: a scratch copy with n1 gives `KeyError: 'classname'` on the 9.1.1 R2-a junit (Deviations 2) |
| read_junit/opnd@+13.1:drop | n2 | `if tc.get("classname") is None:` | KILLED, 2 failed of 89 | refuses[no-name], refuses[empty-name] (assert: no raise / KeyError on no-name) |
| read_junit/opnd@+13.2:drop | n3 | `if not tc.get("name"):` | KILLED, 1 failed of 89 | refuses[no-classname] |
| n4 | n4 | NOT LISTED other-call (hand row): `if not tc.get("name") or not tc.get("classname"):` | KILLED, 1 failed of 89 | test_read_junit_reads_empty_classname (known pass refused) |
| n5 | n5 | NOT LISTED other-call (hand row): `if tc.get("name") is None or tc.get("classname") is None:` | KILLED, 1 failed of 89 | refuses[empty-name] |
| read_junit/or@+13.1:swap | n6 | `if not tc.get("name") and tc.get("classname") is None:` | KILLED, 3 failed of 89 | refuses[no-classname], refuses[no-name], refuses[empty-name] |
| read_junit/not@+13.1:drop | n7 | `if tc.get("name") or tc.get("classname") is None:` | KILLED, 31 failed of 89 | every named element refused: incl. test_read_junit_reads_empty_classname, test_classify_missing_or_bad_junit, b3r, b2[hook] and 27 more runner/probe tests (fenced list) |
| read_junit/cmp@+13.1:is-not | n8 | `if not tc.get("name") or tc.get("classname") is not None:` | KILLED, 31 failed of 89 | same 31 ids as n7 |
| u3 | u3 | scripts/mutants.py `if rc != 0 or n["failed"] != 0 or n["error"] != 0:` -> `if n["failed"] != 0 or n["error"] != 0:` | KILLED, 1 failed of 89 | b2[hook] |
| p7 | p7 | same anchor -> `if rc > 1 or n["failed"] != 0 or n["error"] != 0:` | KILLED, 1 failed of 89 | b2[hook] |

`--check`, run on this file after the table was written:
```
$ python3 scripts/conjuncts.py scripts/probe_guardrails.py read_junit --lines 137-137 --check work/131/05-build-report.md; echo "exit $?"
read_junit/or@+13.1:swap not tc.get("name") or tc.get("classname") is None
read_junit/opnd@+13.1:drop not tc.get("name")
read_junit/not@+13.1:drop not tc.get("name")
read_junit/opnd@+13.2:drop tc.get("classname") is None
read_junit/cmp@+13.1:is-not tc.get("classname") is None
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
CHECK 5 of 5 listed covered, 0 missing, 0 unknown
exit 0
```
The printed keys equal 04 Extra research 3's derived list (d = 137 - 124 = 13).

Lister NOT LISTED lines: other-call 2 (the two `tc.get` calls) -> hand rows n4 (classname falsy instead of None) and n5 (name None instead of falsy); subscript, binop, augassign, int-constant: 0, none needed.

Derived vs measured (04 Tests 3): n0 7, n1 7, n2 2, n3 1, n4 1, n5 1, n6 3, u3 1, p7 1: every count and id set as derived. n7/n8 were derived as "many, at least empty_classname, b3r and b2[hook]": measured 31 each, all three included. All 11 rows KILLED, runner exit 0; ROWS line as printed above.

**Tests 5: the R2-a shape on pytest 9.1.1 (03 step 7), scratch dir outside the repo**
`python3 -m pytest --version` printed `pytest 9.1.1`. `t/test_exit.py` = EXIT_TEST with `returncode=0`; `u/test_exit.py` = EXIT_TEST with `, returncode=1` removed (`pytest.exit("stop")`).
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-04q3c_e1 python3 -m pytest -q -p no:cacheprovider --junit-xml=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/m7/x.xml /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/m7/t/test_exit.py; echo "exit $?"
.
1 passed in 0.15s
!!!!!!!!!!!!!!!!!!!!!!!!! _pytest.outcomes.Exit: stop !!!!!!!!!!!!!!!!!!!!!!!!!!
exit 0
$ cat /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/m7/x.xml
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="1" time="0.151" timestamp="2026-11-30T23:56:37.436810+00:00" hostname="vm"><testcase classname="t.test_exit" name="test_ok" time="0.000" /><testcase time="0.000" /></testsuite></testsuites>
```
Measured: a named `t.test_exit`/`test_ok` and one `<testcase time="0.000" />` with no name and no classname; exit 0. This matches the b2/b3 comment text; no re-derivation needed.
Information line (01 Open Q3, not a gate), `pytest.exit("stop")` with no returncode:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=... python3 -m pytest -q -p no:cacheprovider --junit-xml=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/m7/y.xml /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/m7/u/test_exit.py; echo "exit $?"
.
!!!!!!!!!!!!!!!!!!!!!!!!! _pytest.outcomes.Exit: stop !!!!!!!!!!!!!!!!!!!!!!!!!!
1 passed in 0.15s
exit 2
```
So with no returncode 9.1.1 exits 2 (INTERRUPTED), as `wrap_session` says, not 0 as the `pytest.exit` docstring says.

**Tests 6: repo-wide reader check, probes, suite vs parent (03 step 8)**
Whole suite with junit, run in a detached worktree of 93e14d9 in the scratch dir (`/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/build`): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=... python3 -m pytest -q -p no:cacheprovider --junit-xml=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/all.xml`. First line (env check) and tail, plus the failing check_pipeline lines:
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             131: in progress (FULL: next 06)
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 131 (no log line for I2; 05 has no 'Mutant base:' line (item 124))
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             SKIPPED: none
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-l7_jde_i
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1559 passed, 1 skipped in 279.25s (0:04:39)
exit 1
```
Failures: the same single id as the parent (Tests 1). Its lines add `INCOMPLETE: 131 (no log line for I2; 05 has no 'Mutant base:' line (item 124))`, expected at the draft commit (this file and the I2 line come after the runs).
```
$ python3 -I -c "import importlib.util as u, sys; s = u.spec_from_file_location('pg', 'scripts/probe_guardrails.py'); m = u.module_from_spec(s); s.loader.exec_module(m); print('READ', len(m.read_junit(sys.argv[1])))" /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/all.xml; echo "exit $?"
READ 1561
exit 0
```
1561 = 1559 passed + 1 failed + 1 skipped: every testcase of the repo's own suite is read, 0 refused.

probe_guardrails at the build (`TMPDIR` set inside the scratch dir so its worktrees are there):
```
$ TMPDIR=... PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=... python3 scripts/probe_guardrails.py --ref 93e14d9; echo "exit $?"
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-j6sz0elh
TMPDIR=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/tmp-probe-wn7bjrux
ref 93e14d9 = 93e14d9edf25380df596923e5514389d8ca26a32
baseline tests/test_realtest.py: 0 failed, 50 passed, 0 errors, 0 skipped; 27.5 s
RI-002-063-leading-edge (RI-002): 9 failed, 41 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_leading_edge_100_days_blocks failed: yes; HOLDS; recorded 2026-11-18: 9 failed, 41 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 83.3 s
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_leading_edge_100_days_blocks
    FAILED tests.test_realtest::test_leading_edge_151_days_blocks
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_stock_without_earnings_sells_nothing
RI-002-065-interior-gap (RI-002): 4 failed, 46 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_interior_gap_180_blocks failed: yes; HOLDS; recorded 2026-11-18: 4 failed, 46 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 30.0 s
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_interior_gap_121_blocks
    FAILED tests.test_realtest::test_interior_gap_180_blocks
    FAILED tests.test_realtest::test_real_interior_gap_mo
baseline tests/test_diff_reports.py: 0 failed, 17 passed, 0 errors, 0 skipped; 3.8 s
RI-013-067-1b (RI-013): 1 failed, 16 passed, 0 errors, 0 skipped; target tests/test_diff_reports.py::test_a_nested_key_and_list_in_dict failed: yes; HOLDS; recorded 2026-11-18: 1 failed, 16 passed; code check: n/a (tests/test_diff_reports.py runs scripts/diff_reports.py as REPO/scripts/diff_reports.py (SCRIPT), REPO from tests/conftest.py); 7.5 s
    FAILED tests.test_diff_reports::test_a_nested_key_and_list_in_dict
baseline tests/test_missing_inputs.py: 0 failed, 23 passed, 0 errors, 0 skipped; 3.3 s
RI-002-046-tickers-key (RI-002): 1 failed, 22 passed, 0 errors, 0 skipped; target tests/test_missing_inputs.py::test_ticker_fields_cover_file_and_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 22 passed; code check: n/a (config/tickers.json is data: tests/test_missing_inputs.py test_ticker_fields_cover_file_and_code reads tickers.json from Path(__file__).resolve().parents[1]); 6.6 s
    FAILED tests.test_missing_inputs::test_ticker_fields_cover_file_and_code
baseline tests/test_pipeline_check.py: 1 failed, 805 passed, 0 errors, 0 skipped; 138.8 s
    FAILED tests.test_pipeline_check::test_repo_pipeline_has_no_skipped_items
RI-007-064-work-py (RI-007): pytest not run; target tests/test_pipeline_check.py::test_research_only_work_py_is_research_code failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 8 failed, 82 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 138.8 s
RI-009-037-clash-line (RI-009): pytest not run; target tests/test_pipeline_check.py::test_same_id_on_main_and_open_branch_is_a_clash failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 1 failed, 89 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
RI-010-049-rules-line (RI-010): pytest not run; target tests/test_pipeline_check.py::test_rules_branch_is_reported failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 1 failed, 89 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
RI-011-052-merge-tree (RI-011): pytest not run; target tests/test_pipeline_check.py::test_criss_cross_branch_lists_only_its_own_changes failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 1 failed, 89 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
baseline tests/test_webull_sandbox.py: 0 failed, 18 passed, 0 errors, 0 skipped; 2.4 s
RI-012-059-bare-429 (RI-012): 1 failed, 17 passed, 0 errors, 0 skipped; target tests/test_webull_sandbox.py::test_429_inside_other_text_is_not_retried failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 17 passed; code check: ccbot.broker.webull_sandbox is ccbot/broker/webull_sandbox.py in the worktree; 6.1 s
    FAILED tests.test_webull_sandbox::test_429_inside_other_text_is_not_retried
RI-006-082-suite (RI-006): pytest not run; target tests/test_pipeline_check.py::test_suite_line_dropped_middle_is_incomplete failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-21 (082/05): 5 failed, 299 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
TOTAL: 10 probes, 5 hold, 0 not held, 0 anchor missing, 5 error; 272.6 s
exit 1
```
5 HOLD, 5 ERROR, exit 1: not "every probe HOLDS" (Deviations 1). The 5 ERRORs are the 5 tests/test_pipeline_check.py probes; each says `baseline: exit 1, 1 failed, 805 passed`: their baseline file is red on this branch because of `test_repo_pipeline_has_no_skipped_items` (the parent's own failure). The junit was read (counts printed), so none is a `no junit result` from the new check. Same command at the parent 061b225, using the parent's own probe_guardrails.py (old reader) from the base worktree, `--repo /home/claude/cover-calls --ref 061b225` (selected lines: env, TMPDIR, ref, the pipeline baseline, every probe line cut to its verdict text below, TOTAL, exit):
```
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-saptrepn
TMPDIR=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/tmp-probe-wi1w2rme
ref 061b225 = 061b225b2050dd4bcacad1790f85aa944c20d75e
RI-002-063-leading-edge (RI-002): 9 failed, 41 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_leading_edge_100_days_blocks failed: yes; HOLDS; recorded 2026-11-18: 9 failed, 41 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 84.9 s
RI-002-065-interior-gap (RI-002): 4 failed, 46 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_interior_gap_180_blocks failed: yes; HOLDS; recorded 2026-11-18: 4 failed, 46 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 29.6 s
RI-013-067-1b (RI-013): 1 failed, 16 passed, 0 errors, 0 skipped; target tests/test_diff_reports.py::test_a_nested_key_and_list_in_dict failed: yes; HOLDS; recorded 2026-11-18: 1 failed, 16 passed; code check: n/a (tests/test_diff_reports.py runs scripts/diff_reports.py as REPO/scripts/diff_reports.py (SCRIPT), REPO from tests/conftest.py); 7.5 s
RI-002-046-tickers-key (RI-002): 1 failed, 22 passed, 0 errors, 0 skipped; target tests/test_missing_inputs.py::test_ticker_fields_cover_file_and_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 22 passed; code check: n/a (config/tickers.json is data: tests/test_missing_inputs.py test_ticker_fields_cover_file_and_code reads tickers.json from Path(__file__).resolve().parents[1]); 6.4 s
baseline tests/test_pipeline_check.py: 1 failed, 805 passed, 0 errors, 0 skipped; 140.5 s
RI-007-064-work-py (RI-007): pytest not run; target tests/test_pipeline_check.py::test_research_only_work_py_is_research_code failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 8 failed, 82 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 140.5 s
RI-009-037-clash-line (RI-009): pytest not run; target tests/test_pipeline_check.py::test_same_id_on_main_and_open_branch_is_a_clash failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 1 failed, 89 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
RI-010-049-rules-line (RI-010): pytest not run; target tests/test_pipeline_check.py::test_rules_branch_is_reported failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 1 failed, 89 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
RI-011-052-merge-tree (RI-011): pytest not run; target tests/test_pipeline_check.py::test_criss_cross_branch_lists_only_its_own_changes failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-20 (078/05): 1 failed, 89 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
RI-012-059-bare-429 (RI-012): 1 failed, 17 passed, 0 errors, 0 skipped; target tests/test_webull_sandbox.py::test_429_inside_other_text_is_not_retried failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 17 passed; code check: ccbot.broker.webull_sandbox is ccbot/broker/webull_sandbox.py in the worktree; 6.2 s
RI-006-082-suite (RI-006): pytest not run; target tests/test_pipeline_check.py::test_suite_line_dropped_middle_is_incomplete failed: n/a; ERROR (baseline: exit 1, 1 failed, 805 passed, 0 errors, 0 skipped); recorded 2026-11-21 (082/05): 5 failed, 299 passed (live n/a); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 0.0 s
TOTAL: 10 probes, 5 hold, 0 not held, 0 anchor missing, 5 error; 275.4 s
exit 1
```
Parent: the same 5 HOLD and 5 ERROR with the same baseline text. So 131 changes no probe result.

Suite (repo root, main checkout, after this file was written; plain `python3 -m pytest -q`, the run whose last line is the `Suite:` line):
```
$ git status --porcelain -uall; git log --oneline -1   (before the run, then status again after it)
 M work/131/05-build-report.md
7aa3abe Item 132: A1 result PASS
 M work/131/05-build-report.md
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-79_dop14 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-79_dop14
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-79_dop14 python3 -m pytest -q; echo "exit $?"
(failing check_pipeline lines of the one failure, selected)
E             131: in progress (FULL: next 06)
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 131 (no log line for I2; 05 has no 'Mutant base:' line (item 124))
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             UNCOMMITTED STEP: none
E             SKIPPED: none
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1559 passed, 1 skipped in 289.28s (0:04:49)
exit 1
```
Failing set equals the parent's (Tests 1): `test_repo_pipeline_has_no_skipped_items` only. Its lines are the pre-existing I3 FAIL 122, LOOP LIMIT 122 and UNTRACKED CHANGE ab4effa, plus `INCOMPLETE: 131 (no log line for I2; 05 has no 'Mutant base:' line ...)`, which is this item's own state before this file and its I2 line are committed (the committed 05 at the time was the draft). The only uncommitted path during the run was this file. Not a defect of this build (item 071 analogue); I3 should see the INCOMPLETE 131 entry gone after this commit.

Suite: 1 failed, 1559 passed, 1 skipped in 289.28s (0:04:49)

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 061b225 93e14d9 -- ccbot/ config/` is empty: the build changes scripts/probe_guardrails.py, tests/test_mutants.py, tests/test_probe_guardrails.py and work/131/05-build-report.md only; no TRIGGER file)

## Deviations from plan
1. Tests 6 / request "probe_guardrails' own probes still HOLD": measured 5 HOLD, 5 ERROR, exit 1 at the build, and the same 5 HOLD / 5 ERROR at the parent 061b225 with the old reader. The 5 ERRORs come from the red baseline of tests/test_pipeline_check.py on this branch (`test_repo_pipeline_has_no_skipped_items`: I3 FAIL 122, LOOP LIMIT 122, UNTRACKED CHANGE ab4effa, which existed before 131), not from read_junit. 04 expected 10 of 10. I did not change anything to force them green (no edit to check_pipeline, 122 or the probes). I3 should rerun probe_guardrails when the branch's pipeline test is green, or on main after merge, for the full 10/10.
2. n1 kills by crash (KeyError), as 04 Extra research 2 derived. The runner prints failed ids, not the reason; a scratch copy of the built file with n1 (`/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/n1probe`, env line `True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-131-r1-9qayxd0s/pyc-2osdnu_c`) run on the 9.1.1 R2-a junit printed `KeyError: 'classname'`. n0 is the row that shows the old reader's behaviour (Done).
3. Two mutant rows beyond 03 (n0, n6-n8), from 04 C2/C3; ROWS copied as printed (11), not 03's typed 7 (04 C4).
4. Tests 1 and Tests 6 suite runs were made in detached worktrees in the scratch dir, not in the main checkout, so that another item's uncommitted step file (132 I3 and 139 I1 were writing at the time) could not enter them. The `Suite:` line comes from the main checkout run as required.
5. HEAD moved twice during this round from other items' commits (f1cfee9 Item 139 I1, 7d8495a Item 132 I3); both touch only their own work/ and logs/ files. The build commit 93e14d9 sits on f1cfee9.

6. File count after the build commit (main checkout, 05 changes only under work/):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
The round's 3 files are in 93e14d9 (`git show --stat 93e14d9`: scripts/probe_guardrails.py, tests/test_mutants.py, tests/test_probe_guardrails.py, work/131/05-build-report.md); the I2 log field keeps the pre-commit `3`.

Follow-up (suggested request, 03 step 9; not 131's closure): "BASE has no expected-id reference: `pytest.exit(..., returncode=0)` in a fixture setup, a teardown or a session/collection hook drops later tests with exit 0 and no nameless testcase (01 Open Q2, 02 AGAINST 1, source inference). Compare BASE ids with a `--collect-only -q` id list." RI-016 stays OPEN for that class.

## Recurring issues checked
Read logs/recurring-issues.md first. Open or ESCALATED entries checked against this build: RI-001 (ESCALATED): the read rule's counts are measured, not assumed (READ 1561 with 0 refusals; 9.1.1 junit 1 of 2 read); no "always". RI-014 (OPEN): no clone-depth dependence; b3/b3r build their own fixture repo; the runner and probes use their own worktrees. RI-016 (OPEN): this item; runner at the build+05 commit, `Mutant base:` line copied from the fenced BASE line, kills only by ids passing in BASE; abort follow-up kept open. RI-017 (OPEN): this file has no HTML comment. GUARDED entries that touch this item: RI-002 (the `""` default key removed; absent name/classname refused), RI-006 / item 122 (no typed totals; ROWS and BASE copied), RI-007 (code committed with 05), RI-009 (mutants and probes in scratch worktrees, no git stash), RI-010 / item 125 (lister with `--check`), RI-012 (attribute presence, no substring test), RI-015 (env line on every run).

RI-016: guardrail extended (131): read_junit refuses a `<testcase>` naming no test; the R2-a exit-0 shape gives BASE ERROR exit 2 (b3) and row ERROR exit 1 (b3r); n0 (old reader) and n1 killed by 7 named ids. Stays OPEN for setup/teardown/hook aborts (follow-up above) and until PR merge.
RI-002: no new occurrence; one more default removed (read_junit key).

