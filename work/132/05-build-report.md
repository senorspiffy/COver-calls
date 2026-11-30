# 05 Build report - 132
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i2-builder.md` and `.claude/commands/run-item.md` read in this checkout. Every pytest, mutant and lister run below sets `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPYCACHEPREFIX=<scratch>/pyc-b74bo36b` (made by mkdtemp with prefix `pyc-` inside the scratch dir) on the command itself. Worktrees used, all inside the scratch dir: `parent` (at b7137b8, Tests 1), `count` (at 4fa20f1, file count). The mutant runner made its own under `runs/`.

Commit order (item 053, MB_AGENT): the test change was committed together with a draft of this file as 8d4ad0b (`python3 scripts/commit_step.py ... 132 "Item 132: I2 build (g2, d2 cases) with draft 05" tests/test_mutants.py work/132/05-build-report.md`, 0 log lines), parent 4fa20f1. The mutant run is at 8d4ad0b. This full 05 and the I2 log line are the second commit.

## Changes made (file: what changed)
- tests/test_mutants.py (the only file changed; scripts/mutants.py byte-identical, `git diff 4fa20f1 8d4ad0b -- scripts/ | wc -l` -> `0`):
  - Module docstring (04 Files 1, 03 step 3): "no pyproject, no .gitignore, on purpose" -> "no pyproject (except case d2, which adds one through monkeypatch.setitem), no .gitignore, on purpose". The sentence after it moved to the next line to keep the line under 120 chars; text unchanged.
  - New `test_d2_stale_pyproject_stops_before_base` right after `test_d_stale_test_file_stops_before_base`, `@NO_GIT`, word for word from 04 (setitem, `_isolate`, `_fixture`, `_hook`, row k1, 4-file `_head`, STALE at index 2, `_expect(lines, head[:-1])`, `code == 2`, the two prefix guards). pyproject.toml is never in the shared FILES.
  - New `test_g2_same_count_other_ids_is_ids_changed` right after `test_g_changed_id_set_is_never_killed`, `@NO_GIT`, word for word from 04 (row g2 on tests/test_mod.py, 2-file `_head`, 12 expected lines, `code == 1`).

```
$ git diff --stat 4fa20f1 8d4ad0b
 tests/test_mutants.py       | 35 ++++++++++++++++++++++++++++++++++-
 work/132/05-build-report.md |  6 ++++++
 2 files changed, 40 insertions(+), 1 deletion(-)
```

File count (step 4). The build was committed before this file was finished (MB_AGENT order), so in the main checkout the listing is now empty; the same commands were also run in a scratch worktree at the parent 4fa20f1 with tests/test_mutants.py taken from 8d4ad0b (the state just before the build commit):
```
$ (main checkout, after the build commit 8d4ad0b)
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
$ (scratch worktree <scratch>/count at parent 4fa20f1 + tests/test_mutants.py from 8d4ad0b)
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_mutants.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
```
1 file changed, made by this round; no listed path from another item. The log field uses this `1` (see Deviations 2).

## Connectivity check
- [x] every new function/rule is used: the two new test functions are collected by pytest (whole-file run: 65 passed, was 63) and are the named killers of a1, c-lt (g2) and a5 (d2) in the mutant run below. No helper was added.
- [x] every input has a source, every output has a consumer: inputs are the existing FILES/PATHS fixture (plus the d2-only pyproject.toml through `monkeypatch.setitem`, undone after the test) and the runner's own stdout; outputs are pytest pass/fail, read by the suite and by `scripts/mutants.py` (BASE ids and KILLED rows pasted below).
- [x] every branch ends in a defined result: g2 pins the IDS CHANGED branch with both MISSING and EXTRA lines (exit 1); d2 pins the STALE branch for a name-probed file (exit 2, no DIRTY/BASE/CLEAN line). Host gaps: git absent -> both skip by `NO_GIT` (named in 03 Missing inputs; a skip is not a kill); hook not run -> d2 fails loudly (no skip added).
- [x] no leftover TODOs or unused files: `grep -n "TODO" tests/test_mutants.py` prints nothing; the scratch rows.json lives in the scratch dir only.

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | grep -c .` -> `38`; none is new or changed (`git diff --stat 4fa20f1 8d4ad0b -- ccbot/` prints nothing). No dataclass field and no `>`/`<` test were added; the new asserts are `==` on exit codes, `fullmatch` and whole-line `startswith` on the runner's own lines.

Rules branch (item 113): `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`:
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

## Test output (pasted, not summarized)
Test 1 (04 Tests 1, C2), before editing, full suite at the parent: scratch worktree `<scratch>/parent` at b7137b8 (the branch HEAD when I started; the build's actual parent 4fa20f1 differs from it only in work/ and logs/: `git diff --stat b7137b8 4fa20f1` lists logs/implementation, logs/research, work/133, work/134, work/136, work/137, work/139 only). Command `env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -rfE -p no:cacheprovider`, last lines:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1550 passed, 1 skipped in 297.54s (0:04:57)
```
Parent failing ids: {`tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`}. Its non-`none` check_pipeline lines at the parent (from the assertion text):
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
```
(122 I3 FAIL / LOOP LIMIT and the ab4effa UNTRACKED CHANGE, RI-007 near miss of 124 r1, are on the branch before this build; not defects of this build, item 071.)

Test 2 (04 Tests 2), after editing, unmutated, main checkout:
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py -k "test_g2 or test_d2" --durations=0
..                                                                       [100%]
============================== slowest durations ===============================
2.38s call     tests/test_mutants.py::test_g2_same_count_other_ids_is_ids_changed
0.06s call     tests/test_mutants.py::test_d2_stale_pyproject_stops_before_base

(4 durations < 0.005s hidden.  Use -vv to show these durations.)
2 passed, 63 deselected in 2.56s
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py
.................................................................        [100%]
65 passed in 59.88s
```
d2's hook ran on this host (0.06 s: STALE returns before any pytest child). The `-k` run is a targeted check only; the `Suite:` line below is the full suite.

Test 4 (04 Tests 4, item 125), conjunct lister, main checkout (scripts/mutants.py identical at 8d4ad0b):
```
$ python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --lines 242-242; echo "exit $?"
_row_verdict/cmp@+12.1:eq set(results) != set(base)
_row_verdict/cmp@+12.1:lt set(results) != set(base)
_row_verdict/cmp@+12.1:gt set(results) != set(base)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 3
exit 0
$ python3 scripts/conjuncts.py scripts/mutants.py _probed_files --lines 120-120; echo "exit $?"
_probed_files/cmp@+22.1:not-in PurePosixPath(ln).name in ("conftest.py", "pyproject.toml")
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
exit 0
```
The printed keys and NOT LISTED counts equal 04 Extra research 3 (no derivation miss). NOT LISTED other-call: `set(results)`, `set(base)` (L242) -> hand rows a1 (operands to `len`) and a1m; `files.update`, `ls.stdout.splitlines`, `PurePosixPath` (L120) -> none: dropping `files.update` or `splitlines` changes the probed set for every case (already pinned by every `_head`), and `PurePosixPath(...).name` vs full path is 02 AGAINST 3's (b2)/(b2r) shape; the tuple operand is hand row a5.

Same two commands with `--check work/132/05-build-report.md` (run after this file held the mutant table below; both exit 0):
```
$ python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --lines 242-242 --check work/132/05-build-report.md; echo "exit $?"
_row_verdict/cmp@+12.1:eq set(results) != set(base)
_row_verdict/cmp@+12.1:lt set(results) != set(base)
_row_verdict/cmp@+12.1:gt set(results) != set(base)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py scripts/mutants.py _probed_files --lines 120-120 --check work/132/05-build-report.md; echo "exit $?"
_probed_files/cmp@+22.1:not-in PurePosixPath(ln).name in ("conftest.py", "pyproject.toml")
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
```

Test 3 (04 Tests 3), mutant run at the build+05 commit 8d4ad0b. Rows file `<scratch>/rows.json` (7 rows, all on scripts/mutants.py; each anchor counted 1 in scripts/mutants.py by `src.count(anchor)` before the run: a1 1, a5 1, a1m 1, c-eq 1, c-lt 1, c-gt 1, c-notin 1). A first attempt printed `SETUP: scratch <scratch>/runs is not a directory` and exit 2 (the `--scratch` dir must exist; no row ran, no BASE); after `mkdir <scratch>/runs` the run below is the only evidence. The env-check line (item 107) is the first line of the fence:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/pyc-b74bo36b python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/pyc-b74bo36b
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 scripts/mutants.py --ref 8d4ad0b --rows <scratch>/rows.json --paths tests/test_mutants.py --scratch <scratch>/runs; echo "exit $?"
REF 8d4ad0b = 8d4ad0b434aba2249254385ee8b30d073ca600fe
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8d4ad0b434ab:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 8d4ad0b434ab:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8d4ad0b434ab:tests/conftest.py
FILE tests/test_mutants.py sha256 da173548fc1725c4e02d1ffe33ffa1117e9527c7382cc2ca3ed4c9045a007161 == 8d4ad0b434ab:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-base-rweui5nx
BASE exit 0 | 65 ids | 8d4ad0b434ab | 65 passed, 0 skipped
a1 KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-0-flnu0kai
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
a5 KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-1-j57echqj
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
RESTORED scripts/mutants.py sha256 80df09b6c7b9
a1m SURVIVED | 0 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-2-t7gm2ha7
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-eq KILLED | 11 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-3-2xc7q81t
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-lt KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-4-1q8bk3ry
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-gt KILLED | 2 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-5-5dagr42x
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-notin KILLED | 33 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-132-r1-2rt9kql1/runs/tmpgr5jhbf4/pyc-6-jryomgqt
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
    FAILED tests.test_mutants::test_f2_git_status_failure_is_never_clean
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[empty]
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[true-only]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_t_blob_unreadable_is_not_in_commit
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 7
exit 0
```

Mutant base: 65 ids at 8d4ad0b434ab
Mutant rows: 7

| Key or row | Runner id | Edit (scripts/mutants.py) | Expected (04) | Measured | Result |
|---|---|---|---|---|---|
| a1 | a1 | L242 `if set(results) != set(base):` -> `if len(results) != len(base):` | KILLED by test_g2 (1 of 65) | 1 failed of 65: test_g2_same_count_other_ids_is_ids_changed | KILLED |
| a5 | a5 | L120 `("conftest.py", "pyproject.toml")` -> `("conftest.py",)` | KILLED by test_d2 (1 of 65) | 1 failed of 65: test_d2_stale_pyproject_stops_before_base | KILLED |
| a1m | a1m | L242 -> `if set(base) - set(results):` (information only) | SURVIVED | 0 failed of 65 | SURVIVED |
| _row_verdict/cmp@+12.1:eq | c-eq | L242 `!=` -> `==` | KILLED, test_a and others | 11 failed of 65, incl. test_a, test_g, test_g2 | KILLED |
| _row_verdict/cmp@+12.1:lt | c-lt | L242 `!=` -> `<` | KILLED, test_g2 only | 1 failed of 65: test_g2_same_count_other_ids_is_ids_changed | KILLED |
| _row_verdict/cmp@+12.1:gt | c-gt | L242 `!=` -> `>` | KILLED, test_g and test_g2 | 2 failed of 65: test_g2, test_g | KILLED |
| _probed_files/cmp@+22.1:not-in | c-notin | L120 `.name in` -> `.name not in` | KILLED, test_a and most head-asserting cases | 33 failed of 65, incl. test_a, test_d2, test_g2 | KILLED |

a1m SURVIVED as 03 step 5 and 04 expect (02 AGAINST 3): a missing-only compare `set(base) - set(results)` gives the same lines as `!=` on every fixture shape here, because no case has a row that only adds ids ("+1 -0"). Follow-up (does not block 132): a case whose row adds a test id and removes none, e.g. a row on tests/test_mod.py that appends `def test_g3():` after `def test_g():`, expected `IDS CHANGED (-0 +1)`, would kill a1m. Proposed to the orchestrator as a new item; not built here (04 does not plan it).

Test 5 (04 Tests 5), full suite at the build, main checkout, run from the repo root (HEAD 93c5d47 at start: 8d4ad0b plus other items' work/ and logs/ commits only, `git diff --stat 8d4ad0b 93c5d47` lists logs/implementation, logs/research, work/131, work/133, work/137, work/138, work/139 only):
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -rfE
(assertion lines of the one failure, filtered to non-`none` check entries and item 132)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             132: in progress (FULL: next 06)
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 132 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1552 passed, 1 skipped in 279.56s (0:04:39)
exit 1
```
Suite: 1 failed, 1552 passed, 1 skipped in 279.56s (0:04:39)

Failing ids at the build: {`tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`}, the same set as the parent (Test 1). Its extra entry `INCOMPLETE: 132 (no log line for I2; 05 has no 'Mutant rows:' line ...; 05 has no 'Mutant base:' line ...)` is this item between its two commits: the suite's check read work/132/05-build-report.md before its `Mutant base:`/`Mutant rows:` lines were written (the file was being finished during the run); it clears with this commit and the I2 log line. The other entries (122 I3 FAIL / LOOP LIMIT, 083 RULE NOT SEEN, ab4effa UNTRACKED CHANGE) are the parent's.

`python3 scripts/check_pipeline.py` after this file was complete, before the log line (exit 1), lines that are not complete/LEGACY/none:
```
$ python3 scripts/check_pipeline.py; echo "exit $?"
132: in progress (FULL: next 06)
I3 FAIL: 122
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 132 (no log line for I2)
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
STASH: none
SKIPPED: none
exit 1
```
No `UNTRACKED CHANGE` entry names 8d4ad0b (the only one is ab4effa, item 124 r1). `INCOMPLETE: 132 (no log line for I2)` is cleared by this step's `--log`; I3 re-runs the check.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 4fa20f1 8d4ad0b` lists tests/test_mutants.py and work/132/05-build-report.md only; no TRIGGER file).

## Deviations from plan
1. Parent run sha (04 Tests 1): run at b7137b8, the branch HEAD when I started; other items' orchestrator commits then moved HEAD to 4fa20f1 before my build commit. The two differ only in work/ and logs/ (listed under Test 1), so the parent failing-id set stands.
2. File count timing: 04/MB_AGENT has the build committed with 05 before the mutant run, and I committed before running the step-4 listing in the main checkout, which then printed `0`. I re-ran the same two commands in a scratch worktree at the parent 4fa20f1 with the build's tests/test_mutants.py (exactly the pre-commit state outside work/ and logs/), which printed `1`; that `1` is the log field. Both outputs are pasted above.
3. First mutant attempt exited 2 with `SETUP: scratch ... is not a directory` (no BASE, no row); the run pasted is the second, same command after `mkdir`. Not evidence either way; named here so the exit-2 line is not lost.
4. The module docstring's second sentence moved to its own line (line-length only; text unchanged).
No change to the plan's code or expectations; every measured result equals 04's derived result.

## Recurring issues checked (item 013)
Read logs/recurring-issues.md first. Open or ESCALATED entries:
RI-001: ESCALATED, unchanged (every count measured: anchors by `src.count`, BASE 65 and ROWS 7 copied from the runner, lister keys printed by conjuncts.py, file count by `grep -c .`)
RI-014: OPEN, unchanged (the new cases build their own fixture repos; the runner uses a worktree of a committed sha; no clone-depth dependence)
RI-016: OPEN, unchanged; this item adds the pins A1 asked for: a1 and a5 now KILLED by g2 and d2 at 8d4ad0b (runner sha256 vs build, BASE exit 0, same 65 ids per row)
RI-017: OPEN, not touched (no shared log edited by hand; log line by `--log`, commit by commit_step.py)
GUARDED entries that touch this item:
RI-002: GUARDED, held (BASE n and skips copied from the fenced line, never defaulted; a skipped g2/d2 is named as not a kill)
RI-006: GUARDED, held (ROWS 7, BASE 65, CONJUNCTS 3/1, CHECK lines and the file count printed by commands, none typed)
RI-007: GUARDED, held (code committed together with 05 in 8d4ad0b; mutants run only at that sha)
RI-009: GUARDED, held (own mkdtemp dir, worktrees inside it, no git stash, no other item's file touched)
RI-010: GUARDED, held (lister duty done for both pinned lines; every printed key has a row)
RI-012: GUARDED, held (whole-line fullmatch and prefix checks only)
RI-015: GUARDED, held (`True <pyc dir>` env line pasted above the mutant results; every run with both variables)
RI-003, RI-004, RI-005, RI-008, RI-011, RI-013: checked, not touched.
