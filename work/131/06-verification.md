# 06 Verification - 131
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9

All my runs were made in that scratch dir: a detached worktree of the head 8960376 (`<scratch>/head`, I2's 05 + log commit; its code equals the build 93e14d9: `git diff --stat 93e14d9 8960376 -- scripts tests ccbot config` printed nothing), a detached worktree of origin/main 8072c15 (`<scratch>/main`), and the runner's own worktree of 93e14d9 under `<scratch>/runs`. In /home/claude/cover-calls I ran only git reads, `git worktree add`, read-only `python3 scripts/check_pipeline.py`, the `--log` line and the commit (item 135 was being built there; I touched none of its files). No git stash, no `git add -A`, no push, no brokerage connection.

## I1 audit (plan vs research)
04 follows 03's implementation map step by step; its Rule trace lists every 03 step (1-9, Missing inputs, Self-check, corrections) with a plan line, and the only DROPPED entries are the typed `ROWS 7` (item 122) and research-text corrections nothing rests on. The five changes from 03 are each reasoned and sourced:
- C1 (check placed directly above the key line): same behaviour, nothing between the loop head and the key line reads the attributes or returns (checked in the diff below: only `tags`/`status` lines sit between).
- C2 (n0 = old reader restored): correct catch. With 03's step 1 the key has no default, so 03's n1 (`if False:`) crashes with KeyError instead of reproducing R2-a. n0 is the only row that shows the request's Done ("a mutant that drops the check is killed by a named test") on the real old code. Confirmed by my run (n0 7 failed) and by my direct read below (old reader returns `('', ''): 'passed'`).
- C3 (n6-n8 from the lister keys): derived from scripts/conjuncts.py; the printed keys equal the derived list (my conjuncts run below).
- C4 (no typed row total), C5 (b3r pattern is code, not a table cell): both correct.
- Extra research 1 (windyroad JUnit.xsd: `name` and `classname` `use="required"`, type `xs:token`) supports 03's exact rule (refuse missing/empty name, missing classname; keep `classname=""`); it adds context only and changes no step. The failed Debian fetches and the off-topic pytest #8035 are stated as unused. No unsourced addition.
- Conflict check with 132 (same test file, placement by text): correct; 131's edits sit after `test_b2_...` and do not touch 132's tests.

## I2 audit (build vs plan)
Code diff `git diff 061b225 93e14d9 -- scripts tests` read line by line against 04 Files 1-3:
- scripts/probe_guardrails.py: JunitError docstring, read_junit docstring, the item-131 comment, `if not tc.get("name") or tc.get("classname") is None:`, `raise JunitError(f"<testcase> names no test: {dict(tc.attrib)}")`, and `key = (tc.attrib["classname"], tc.attrib["name"])` replacing the `""` default: all as planned (the docstring wraps on two lines; same text). Nothing else changed (diff is 8+/3-).
- tests/test_probe_guardrails.py: `_NAMED` constant (helper, not in 04 but only factors out the named element both tests use); `test_read_junit_refuses_testcase_naming_no_test` with ids no-attrs, no-classname, no-name, empty-name and the four bad elements exactly as 03 step 2(a), each placed after a named element; asserts `pytest.raises(pg.JunitError)` and the classify tuple. `test_read_junit_reads_empty_classname` asserts the exact dict and `junit_key("tests/test_x.py") == ("", "tests.test_x")`. As planned.
- tests/test_mutants.py: b2 `why` -> `"no junit result"`, comment and docstring as 04 (text-placed); b3 and b3r (`@NO_GIT`) with the expected line lists, exit codes and the `BASE exit 0` absence check exactly as 04; b3r pattern per C5. EXIT_TEST/EXIT_HOOK unchanged. scripts/mutants.py unchanged (`git diff 061b225 93e14d9 -- scripts/mutants.py` empty).
- Connectivity re-done: every JunitError raise site is caught by type at all four readers (`grep -n JunitError` in head: probe_guardrails.py L154 `classify`, L254 `_baseline`; mutants.py L389 BASE, L455 row), each mapping to an existing "no junit result" text. No caller matches the new message text (`grep -rn "names no test" scripts tests` hits only the raise and one test docstring). New tests are collected and run (suite below). No leftover TODO.
- 05's grep reasons checked: the missing-data grep finds no new hit (ccbot/ untouched; the one probe_guardrails.py hit is the existing L82 anchor string); the change removes a default rather than adding one. Agreed.
- 05 Deviation 1 (probes 5 HOLD / 5 ERROR at the build and the parent): I2's explanation is right, and I made the fair check the orchestrator asked for (Tests re-run, probe section): 131's probe_guardrails.py on a worktree of origin/main gives 10 of 10 HOLD, exit 0. So 131's reader keeps every probe holding wherever the probe baseline is green; on this branch the 5 test_pipeline_check probes cannot run at all (baseline red from 122 / ab4effa / 083, identical with the old reader at 061b225 per 05), which is a branch state, not a 131 effect. This meets the request's "probe_guardrails' own probes still HOLD" and 04 Tests 6; it is not a deviation that blocks.
- 05 Deviations 2-6: n1 by KeyError (as 04 derived), extra rows from 04, worktree runs, HEAD movement, file count: all accurate.
- Real-data: not a TRIGGER item (no ccbot/, config/, data/ change), so no head realtest run is needed.

## Tests re-run (output)
Python: `python3 --version` -> `Python 3.13.18`; `python3 -m pytest --version` -> `pytest 9.1.1`. Oldest-python: `which python3.10 python3.11` printed only `/usr/bin/python3.11` (python3.10 not on PATH); the compile test ran on 3.11 and passed, not skipped:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 -m pytest -q -p no:cacheprovider tests/test_safety.py::test_every_py_compiles_on_oldest_python -rA   (in <scratch>/head)
PASSED tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed in 0.21s
```

**check_handoff** (in `<scratch>/head`):
```
$ python3 scripts/check_handoff.py 131; echo "exit $?"
sources count (unique URLs in 01-research.md): 9
fact-check rows: 53
totals line: 53 rows -> 49 as-is, 4 fixed, 0 removed
PASS
exit 0
```

**Full suite at head 8960376** (my worktree; the first three lines are the env check, `git log --oneline -1` and the dirty-file count before the run):
```
$ cd <scratch>/head; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'; git log --oneline -1; git status --porcelain -uall | wc -l
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 -m pytest -q -p no:cacheprovider --junit-xml=<scratch>/all.xml -rfs 2>&1 | tail -40; echo "exit ${PIPESTATUS[0]}"
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/pyc-7z4fx00w
8960376 Item 131: 00:27 | I2 | 131 | 3 files changed | tests 1 failed, 1559 passed, 1 skipped in 289.28s (0:04:49)
0
E             132: complete (FULL)
E             133: in progress (FULL: next 05)
E             134: in progress (FULL: next 05)
E             135: in progress (FULL: next 05)
E             136: in progress (FULL: next 05)
E             137: in progress (FULL: next 05)
E             138: in progress (FULL: next 05)
E             139: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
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
E             
E           assert 1 == 0

tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
1 failed, 1559 passed, 1 skipped in 291.91s (0:04:51)
exit 1
```
Failing set: `tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items` only, the same single id as 05 Tests 1 (parent 061b225) and 05 Tests 6 (build). Its causes in the lines above are pre-existing and not 131's: I3 FAIL 122, LOOP LIMIT 122, RULE NOT SEEN 083, UNTRACKED CHANGE ab4effa. At the head `INCOMPLETE: none` (05's draft-time `INCOMPLETE: 131` is gone, as I2 predicted). The one skip is exchange_calendars (not installed), as in 05. Counts `1 failed, 1559 passed, 1 skipped` equal 05's `Suite:` line.

**Repo-wide read check** (built reader on my own suite junit; 03 step 8 / RI-001 feasibility count):
```
$ cd <scratch>/bin; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 -I -c "import importlib.util as u, sys; s = u.spec_from_file_location('pg', sys.argv[1]); m = u.module_from_spec(s); s.loader.exec_module(m); print('READ', len(m.read_junit(sys.argv[2])))" <scratch>/head/scripts/probe_guardrails.py <scratch>/all.xml; echo "exit $?"
READ 1561
exit 0
$ grep -o "<testcase" <scratch>/all.xml | wc -l
1561
```
1561 elements, 1561 keys read, 0 refused (= 1 failed + 1559 passed + 1 skipped). This matches 05's `READ 1561` and 04's feasibility claim (0 expected refusals on the repo's own suite).

**RI-001 feasibility re-run and BUG guardrail: the R2-a shape on pytest 9.1.1** (EXIT_TEST taken from tests/test_mutants.py at head with `ast.literal_eval`, `returncode=1` -> `returncode=0`):
```
$ cat <scratch>/m/t/test_exit.py
import pytest


def test_ok():
    assert True


def test_zz():
    pytest.exit("stop", returncode=0)


def test_zzz():
    assert True
$ cd <scratch>/m; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 -m pytest -q -p no:cacheprovider --junit-xml=<scratch>/m/x.xml <scratch>/m/t/test_exit.py; echo "exit $?"
.
1 passed in 0.15s
!!!!!!!!!!!!!!!!!!!!!!!!! _pytest.outcomes.Exit: stop !!!!!!!!!!!!!!!!!!!!!!!!!!
exit 0
$ cat <scratch>/m/x.xml
<?xml version="1.0" encoding="utf-8"?><testsuites name="pytest tests"><testsuite name="pytest" errors="0" failures="0" skipped="0" tests="1" time="0.154" timestamp="2026-12-01T00:29:31.914497+00:00" hostname="vm"><testcase classname="t.test_exit" name="test_ok" time="0.000" /><testcase time="0.000" /></testsuite></testsuites>
$ (built reader, 93e14d9 = head file) read_junit + classify(0, x.xml, 't/test_exit.py::test_ok', None)
JunitError <testcase> names no test: {'time': '0.000'}
('ERROR (no junit result)', None)
$ (parent 061b225 reader: git show 061b225:scripts/probe_guardrails.py > <scratch>/bin/pg_parent.py) read_junit
READ {('t.test_exit', 'test_ok'): 'passed', ('', ''): 'passed'}
```
So the original error is real at the parent (the nameless element becomes passed id `('', '')`, exit 0), and the guardrail refuses it at the build. Feasibility as measured: 1 of 2 elements in the R2-a junit pass the read rule (test_ok), 1 refused; 1561 of 1561 in the repo suite pass; 04's cited numbers ("1 of 2", "0 expected refusals") match.

**Would the guardrail have caught the original error (BUG, step 3):** yes, shown three ways. (1) The direct read above. (2) In my mutant run, n0 restores the old reader byte for byte (`key = (tc.get("classname", ""), tc.get("name", ""))`) and is KILLED by 7 named ids, including `test_b3_base_exit_0_aborted_stops` (the request's exit-0 fixture: it now expects `BASE ERROR (no junit result)`, exit 2) and `test_b3r_row_exit_0_aborted_is_error` (row `ERROR (no junit result)`, exit 1). (3) n1 (check dropped) is killed by the same 7 ids (by KeyError, as 04 derived).

**RI-002 (put back one removed default in a scratch copy, show >= 1 test fails, restore):** done by the shared runner, never in the repo: row n0 puts back the removed `""` defaults in the runner's own worktree of 93e14d9 under `<scratch>/runs`, 7 failed of 89 ids, then `RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910` (fence below).

**Mutant run (mine) at the build+05 commit 93e14d9** (rows.json written by me from 04 Tests 3 with `<scratch>/bin/mkrows.py`; anchors counted on `git show 93e14d9:<file>`: `n0 anchor count 1` ... `p7 anchor count 1`, all 11 printed 1). The first fence line is the env check for the runner's process; the runner gives each pytest child its own prefix and prints its `ENV` line. Command: `cd <scratch>/head; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-czl_w5kx python3 scripts/mutants.py --ref 93e14d9 --rows <scratch>/rows.json --paths tests/test_probe_guardrails.py tests/test_mutants.py --scratch <scratch>/runs; echo "exit $?"`. Whole output:
```
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/pyc-czl_w5kx
REF 93e14d9 = 93e14d9edf25380df596923e5514389d8ca26a32
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 93e14d9edf25:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 93e14d9edf25:scripts/mutants.py
FILE scripts/probe_guardrails.py sha256 48c6bcdf59105ed948c7555293567853812ec970597e13e28591d8ef8dc17b22 == 93e14d9edf25:scripts/probe_guardrails.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 93e14d9edf25:tests/conftest.py
FILE tests/test_mutants.py sha256 56cbaf76143db28d51031808f23f2655c14a667e88e40fc5a558070fbd4b9a5f == 93e14d9edf25:tests/test_mutants.py
FILE tests/test_probe_guardrails.py sha256 9ad71373f9adb740996d7754a1d432e8c836a42ac95584a1e324ebf346b3ab82 == 93e14d9edf25:tests/test_probe_guardrails.py
CLEAN 0 lines
SELECT tests/test_probe_guardrails.py tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-base-fa1hgu41
BASE exit 0 | 89 ids | 93e14d9edf25 | 89 passed, 0 skipped
n0 KILLED | 7 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-0-g4tunska
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-attrs]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n1 KILLED | 7 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-1-rxo2_n_p
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b3_base_exit_0_aborted_stops
    FAILED tests.test_mutants::test_b3r_row_exit_0_aborted_is_error
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-attrs]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n2 KILLED | 2 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-2-x7e0gubk
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n3 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-3-fbmx6ve5
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n4 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-4-83bxd_lc
    FAILED tests.test_probe_guardrails::test_read_junit_reads_empty_classname
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n5 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-5-pb7tp4nk
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n6 KILLED | 3 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-6-_28tkpv5
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[empty-name]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-classname]
    FAILED tests.test_probe_guardrails::test_read_junit_refuses_testcase_naming_no_test[no-name]
RESTORED scripts/probe_guardrails.py sha256 48c6bcdf5910
n7 KILLED | 31 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-7-tm9axfii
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
n8 KILLED | 31 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-8-4eyy066i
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
u3 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-9-lekisrzk
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
p7 KILLED | 1 failed of 89 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/runs/tmph_aj29nl/pyc-10-72mge2r1
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 11
exit 0
```
Every row line and every failed id equals 05's run (I stripped the `ENV` paths from both outputs and `diff` printed nothing: IDENTICAL). 05's runner printed `ROWS 11` with base `89 ids at 93e14d9edf25` (quoted, not my count).

Mutant base: 89 ids at 93e14d9edf25
Mutant rows: 11

| Key or row | Runner id | Mutation (anchor -> replacement) | Result (my run) | Failed ids (fixture; how) |
|---|---|---|---|---|
| n0 | n0 | old reader restored: `if`/`raise`/key lines -> `key = (tc.get("classname", ""), tc.get("name", ""))` | KILLED, 7 failed of 89 | 4 refuse params, b2[exit], b3, b3r (old `('', '')` passed id) |
| n1 | n1 | `if False:` | KILLED, 7 failed of 89 | same 7 ids (KeyError on the nameless element) |
| read_junit/opnd@+13.1:drop | n2 | `if tc.get("classname") is None:` | KILLED, 2 failed of 89 | refuses[no-name], refuses[empty-name] |
| read_junit/opnd@+13.2:drop | n3 | `if not tc.get("name"):` | KILLED, 1 failed of 89 | refuses[no-classname] |
| n4 | n4 | NOT LISTED other-call hand row: `if not tc.get("name") or not tc.get("classname"):` | KILLED, 1 failed of 89 | test_read_junit_reads_empty_classname |
| n5 | n5 | NOT LISTED other-call hand row: `if tc.get("name") is None or tc.get("classname") is None:` | KILLED, 1 failed of 89 | refuses[empty-name] |
| read_junit/or@+13.1:swap | n6 | `if not tc.get("name") and tc.get("classname") is None:` | KILLED, 3 failed of 89 | refuses[no-classname], [no-name], [empty-name] |
| read_junit/not@+13.1:drop | n7 | `if tc.get("name") or tc.get("classname") is None:` | KILLED, 31 failed of 89 | every named element refused (fenced list) |
| read_junit/cmp@+13.1:is-not | n8 | `if not tc.get("name") or tc.get("classname") is not None:` | KILLED, 31 failed of 89 | same 31 ids as n7 |
| u3 | u3 | mutants.py `if rc != 0 or n["failed"] != 0 or n["error"] != 0:` -> `if n["failed"] != 0 or n["error"] != 0:` | KILLED, 1 failed of 89 | b2[hook] |
| p7 | p7 | same anchor -> `if rc > 1 or n["failed"] != 0 or n["error"] != 0:` | KILLED, 1 failed of 89 | b2[hook] |

Every kill is a failed id that passed in BASE (BASE: 89 passed, 0 skipped), so no `NO_GIT` skip hides a kill.

**Compound checks (item 125)**, lister on the built `if` line (`grep -n` in head: `124:def read_junit(path):`, `137:        if not tc.get("name") or tc.get("classname") is None:`). With `--check` on 05:
```
$ cd <scratch>/head; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 scripts/conjuncts.py scripts/probe_guardrails.py read_junit --lines 137-137 --check work/131/05-build-report.md; echo "exit $?"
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
With `--check` on this file (06), run after the table above was written:
```
$ cd <scratch>/head; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-7z4fx00w python3 scripts/conjuncts.py scripts/probe_guardrails.py read_junit --lines 137-137 --check /home/claude/cover-calls/work/131/06-verification.md; echo "exit $?"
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

**Probes, fair check (orchestrator's question; request "probe_guardrails' own probes still HOLD", 04 Tests 6).** 05 measured 5 HOLD / 5 ERROR at both the build and the parent because the 5 tests/test_pipeline_check.py probes have a red baseline on this branch. origin/main (8072c15) is an ancestor of HEAD and its probe_guardrails.py differs from 93e14d9's by exactly 131's patch (`git diff origin/main 93e14d9 -- scripts/probe_guardrails.py` equals `git diff 061b225 93e14d9 -- scripts/probe_guardrails.py`: `diff` printed nothing). So I made a worktree of origin/main, wrote 93e14d9's probe_guardrails.py into it (sha256 equal, below), and ran that script against `--ref origin/main`: the probe worktrees hold main's code and tests, the process reading every junit is 131's reader. Whole output:
```
$ git -C /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/main log --oneline -1; git -C /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/main diff --stat
8072c15 Daily audit 2026-11-30 addendum: item 139 (unclosed comment hid recurring-issues.md), RI-017
 scripts/probe_guardrails.py | 11 ++++++++---
 1 file changed, 8 insertions(+), 3 deletions(-)
48c6bcdf59105ed948c7555293567853812ec970597e13e28591d8ef8dc17b22  scripts/probe_guardrails.py
48c6bcdf59105ed948c7555293567853812ec970597e13e28591d8ef8dc17b22  -
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/pyc-5jacgku9
TMPDIR=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-131-r1-g8uafmy9/tmp-probe-main-3j1ad_45
ref origin/main = 8072c15907906c858309c3e5575bdb87c2a95aeb
baseline tests/test_realtest.py: 0 failed, 50 passed, 0 errors, 0 skipped; 28.2 s
RI-002-063-leading-edge (RI-002): 9 failed, 41 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_leading_edge_100_days_blocks failed: yes; HOLDS; recorded 2026-11-18: 9 failed, 41 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 82.2 s
    FAILED tests.test_realtest::test_drop_input[earnings]
    FAILED tests.test_realtest::test_drop_input[earnings_before_first]
    FAILED tests.test_realtest::test_empty_earnings_file_warns_and_lead_is_null
    FAILED tests.test_realtest::test_leading_edge_100_days_blocks
    FAILED tests.test_realtest::test_leading_edge_151_days_blocks
    FAILED tests.test_realtest::test_real_counts_bac[d0.150_dte14-24_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.275_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_real_counts_bac[d0.450_dte30-45_noE_hold_bid]
    FAILED tests.test_realtest::test_stock_without_earnings_sells_nothing
RI-002-065-interior-gap (RI-002): 4 failed, 46 passed, 0 errors, 0 skipped; target tests/test_realtest.py::test_interior_gap_180_blocks failed: yes; HOLDS; recorded 2026-11-18: 4 failed, 46 passed; code check: ccbot.realtest is ccbot/realtest.py in the worktree; 27.0 s
    FAILED tests.test_realtest::test_drop_input[earnings_interior_gap]
    FAILED tests.test_realtest::test_interior_gap_121_blocks
    FAILED tests.test_realtest::test_interior_gap_180_blocks
    FAILED tests.test_realtest::test_real_interior_gap_mo
baseline tests/test_diff_reports.py: 0 failed, 17 passed, 0 errors, 0 skipped; 4.0 s
RI-013-067-1b (RI-013): 1 failed, 16 passed, 0 errors, 0 skipped; target tests/test_diff_reports.py::test_a_nested_key_and_list_in_dict failed: yes; HOLDS; recorded 2026-11-18: 1 failed, 16 passed; code check: n/a (tests/test_diff_reports.py runs scripts/diff_reports.py as REPO/scripts/diff_reports.py (SCRIPT), REPO from tests/conftest.py); 7.7 s
    FAILED tests.test_diff_reports::test_a_nested_key_and_list_in_dict
baseline tests/test_missing_inputs.py: 0 failed, 23 passed, 0 errors, 0 skipped; 3.2 s
RI-002-046-tickers-key (RI-002): 1 failed, 22 passed, 0 errors, 0 skipped; target tests/test_missing_inputs.py::test_ticker_fields_cover_file_and_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 22 passed; code check: n/a (config/tickers.json is data: tests/test_missing_inputs.py test_ticker_fields_cover_file_and_code reads tickers.json from Path(__file__).resolve().parents[1]); 6.4 s
    FAILED tests.test_missing_inputs::test_ticker_fields_cover_file_and_code
baseline tests/test_pipeline_check.py: 0 failed, 518 passed, 0 errors, 0 skipped; 115.3 s
RI-007-064-work-py (RI-007): 8 failed, 510 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_research_only_work_py_is_research_code failed: yes; HOLDS; recorded 2026-11-20 (078/05): 8 failed, 82 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 280.5 s
    FAILED tests.test_pipeline_check::test_is_code_examples
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_research_code_rules
    FAILED tests.test_pipeline_check::test_research_only_branch_nested_py_is_seen
    FAILED tests.test_pipeline_check::test_research_only_branch_work_py_is_branch_skipped
    FAILED tests.test_pipeline_check::test_research_only_work_py_is_research_code
    FAILED tests.test_pipeline_check::test_work_code_pattern[work/061/diag_keep.py-True]
    FAILED tests.test_pipeline_check::test_work_code_pattern[work/160/sub/x.py-True]
RI-009-037-clash-line (RI-009): 2 failed, 516 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_same_id_on_main_and_open_branch_is_a_clash failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed (live differs); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 176.6 s
    FAILED tests.test_pipeline_check::test_same_id_on_main_and_open_branch_is_a_clash
    FAILED tests.test_pipeline_check::test_unreadable_request_still_clashes
RI-010-049-rules-line (RI-010): 1 failed, 517 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_rules_branch_is_reported failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 120.8 s
    FAILED tests.test_pipeline_check::test_rules_branch_is_reported
RI-011-052-merge-tree (RI-011): 1 failed, 517 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_criss_cross_branch_lists_only_its_own_changes failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 89 passed; code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 124.5 s
    FAILED tests.test_pipeline_check::test_criss_cross_branch_lists_only_its_own_changes
baseline tests/test_webull_sandbox.py: 0 failed, 18 passed, 0 errors, 0 skipped; 5.7 s
RI-012-059-bare-429 (RI-012): 1 failed, 17 passed, 0 errors, 0 skipped; target tests/test_webull_sandbox.py::test_429_inside_other_text_is_not_retried failed: yes; HOLDS; recorded 2026-11-20 (078/05): 1 failed, 17 passed; code check: ccbot.broker.webull_sandbox is ccbot/broker/webull_sandbox.py in the worktree; 13.0 s
    FAILED tests.test_webull_sandbox::test_429_inside_other_text_is_not_retried
RI-006-082-suite (RI-006): 6 failed, 512 passed, 0 errors, 0 skipped; target tests/test_pipeline_check.py::test_suite_line_dropped_middle_is_incomplete failed: yes; HOLDS; recorded 2026-11-21 (082/05): 5 failed, 299 passed (live differs); code check: n/a (tests/test_pipeline_check.py runs scripts/check_pipeline.py as REPO/scripts/check_pipeline.py (_run) and imports check_pipeline after sys.path.insert(0, REPO/scripts) (_cp), REPO from tests/conftest.py); 121.5 s
    FAILED tests.test_pipeline_check::test_suite_compared_with_last_i2_line
    FAILED tests.test_pipeline_check::test_suite_line_dropped_middle_is_incomplete
    FAILED tests.test_pipeline_check::test_suite_line_part_of_field_is_incomplete[S3-tail]
    FAILED tests.test_pipeline_check::test_suite_line_part_of_field_is_incomplete[S4-note]
    FAILED tests.test_pipeline_check::test_timed_gate_not_seen_keeps_suite_check
    FAILED tests.test_pipeline_check::test_unfilled_template_suite_line_is_incomplete
TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error; 960.4 s
exit 0
```
TOTAL: 10 probes, 10 hold, exit 0, with every junit read by 131's reader, including the five tests/test_pipeline_check.py probes whose baseline is green on main (`baseline tests/test_pipeline_check.py: 0 failed, 518 passed`). Two probes print `live differs` against their recorded count (RI-009 2 failed vs 1; RI-006 6 failed vs 5); that is main's own test growth since 078/082, the target fails in both (`failed: yes`, HOLDS), and the marker is information, not a verdict. So 131's change keeps every probe holding where the baseline can run; on this branch the 5 ERRORs come from the branch's red pipeline test (identical at 061b225 with the old reader, 05), not from 131. I did not re-run the probes at the head on this branch: 05 already shows they are identical to the parent there, and the main run is the stricter test of the reader.

**Observation (not 131's, already in work):** after my full suite in `<scratch>/head` (env had PYTHONDONTWRITEBYTECODE=1 and a prefix), `find <scratch>/head -name "*.pyc"` printed 2 files written at 00:29:16 and 00:29:24, `scripts/__pycache__/check_pipeline.cpython-313.pyc` and `scripts/__pycache__/probe_guardrails.cpython-313.pyc`: some test's child process does not inherit the bytecode env. This is the RI-015 near miss that item 137 (b) is fixing; its Done line ("no new .pyc after a full suite") covers probe_guardrails' .pyc as well as check_pipeline's, so 137's verifier should check both. 131 adds no subprocess call, and my mutant run used its own worktree and prefixes (the stray .pyc files match the head source and were in a different worktree), so no result above was read from them.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 061b225 8960376 -- ccbot/ config/ data/` printed nothing; the build changes scripts/probe_guardrails.py, tests/test_mutants.py, tests/test_probe_guardrails.py, work/131/05-build-report.md; no TRIGGER file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017, RI-002, RI-012, RI-015 (open or ESCALATED: RI-001, RI-014, RI-016, RI-017; plus GUARDED entries this item touches)
- RI-001 (ESCALATED): the read rule's feasibility was re-run, not copied: R2-a junit 1 of 2 elements read, repo suite 1561 of 1561 read (0 refused), probes 10 of 10 HOLD on main. Numbers in 04/05 match.
- RI-014 (OPEN): no clone-depth dependence; b3/b3r build their own fixture repo; my runs used fresh worktrees.
- RI-016 (OPEN): this item closes the R2-a near miss (nameless testcase). Runner at the build+05 commit, `Mutant base:` copied from my fenced BASE line, kills by ids that passed in BASE. Still OPEN for setup/teardown/hook aborts (follow-up below) and until PR #43 / this branch is merged.
- RI-017 (OPEN): this file has no HTML comment (the template's comment lines were left out on purpose).
- RI-002 (GUARDED): the `""` key default is removed; restoring it (n0) is killed by 7 tests.
- RI-012 (GUARDED): the new check is attribute presence, no text match; no caller matches the JunitError message (grep above), so no negative text test is needed.
- RI-015 (GUARDED): every run above set PYTHONDONTWRITEBYTECODE=1 and a fresh mkdtemp `pyc-` prefix, with the env line pasted; stray .pyc observation above goes to 137.

## Pipeline line (step 2)
check_pipeline line: `131: awaiting A1 (FULL)`

(`python3 scripts/check_pipeline.py` from /home/claude/cover-calls after this file, 07 and the `--log` line were written; exit 1 from other items' entries: `AWAITING A1: 131, 135`, and the pre-existing I3 FAIL / LOOP LIMIT 122 and UNTRACKED CHANGE ab4effa. Not SKIPPED, not INCOMPLETE.)

## Sent back / sent to Audit
Sent to Audit (07-audit-task.md). No send-back. Follow-ups (not 131's closure):
1. As 05/03 step 9: BASE has no expected-id reference; `pytest.exit(..., returncode=0)` in a fixture setup, a teardown or a session/collection hook drops later tests with exit 0 and no nameless testcase. Compare BASE ids with a `--collect-only -q` id list. RI-016 stays OPEN for that class.
2. For 137: the stray .pyc after a full suite includes scripts/__pycache__/probe_guardrails.cpython-313.pyc, not only check_pipeline's.
3. Probe re-run on this branch once its pipeline test is green (after 122 and ab4effa are resolved), or on main after merge: expect 10 of 10, as on main with 131's reader above.
