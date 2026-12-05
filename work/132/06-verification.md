# 06 Verification - 132
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i3-verifier.md` and `.claude/commands/run-item.md` read in this checkout. All test, mutant and lister runs were made in my own detached worktree `<scratch>/head` at 061b225 (build 8d4ad0b + full 05 + I2 log line; `git diff --stat 8d4ad0b 061b225` lists only logs/ and work/ files), never in the main checkout (item 131 is being built there). Every pytest/mutant/lister run sets `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPYCACHEPREFIX=<scratch>/pyc-6ih4e972` (made by mkdtemp with prefix `pyc-` inside the scratch dir) on the command. No git stash was run.

## I1 audit (plan vs research)
- 04 Files 1 carries 03 map steps 1-3 word for word: g2 row, 2-file head, 12 expected lines, `code == 1`; d2 order setitem -> `_isolate` -> `_fixture` -> `_hook`, row k1, 4-file head, STALE at index 2, `head[:-1]`, `code == 2`, both prefix guards; docstring clause. 03's two corrections (a5 killed at index 2, not by length; pyproject.toml kept out of shared FILES) are traced in 04's Rule trace.
- Additions beyond 03, each sourced: C1 (four lister-key rows c-eq/c-lt/c-gt/c-notin) comes from the template's Compound checks duty (item 125) and conjuncts.py rules, derived in Extra research 3; the measured keys equal the derived ones (lister output below). C2 (parent failing ids by name) sharpens 03 step 6 under RI-006. Extra research 1 and 2 are information only, sourced to git-scm.com, and change no code. No unsourced addition.
- No rule the person follows (001) is touched; tooling only.

## I2 audit (build vs plan)
- `git diff 4fa20f1 8d4ad0b -- tests/test_mutants.py` read line by line: docstring clause as in 04 Files 1 (the following sentence moved to its own line, 05 Deviation 4, text unchanged); `test_d2_stale_pyproject_stops_before_base` placed after `test_d_...`, `test_g2_same_count_other_ids_is_ids_changed` placed after `test_g_...`, both `@NO_GIT`, code and docstrings equal to 04. No other file outside work/ and logs/ changed: `git diff --stat 4fa20f1 061b225 -- . ':!work' ':!logs'` -> `tests/test_mutants.py | 35 ++++++++++++++++++++++++++++++++++-` / `1 file changed, 34 insertions(+), 1 deletion(-)`. scripts/mutants.py is byte-identical (runner FILE line sha256 80df09b6c7b9... equal at 4fa20f1 and 061b225).
- Commit order (item 053): code committed together with draft 05 in 8d4ad0b; 05 finished plus I2 log line in 061b225. I2's mutant run was at 8d4ad0b (holds build + 05); mine is at 061b225 (same tests/test_mutants.py sha256 da173548fc17...).
- Connectivity re-done: both new test functions are collected (BASE 65 ids, was 63 at the parent, runs below) and each is a named killer (g2: a1, c-lt, x-extra; d2: a5). Inputs: FILES/PATHS fixture plus d2's setitem (undone by monkeypatch); outputs: the runner's own lines and exit code. No helper, no TODO (`grep -n "TODO" tests/test_mutants.py` -> no output, exit 1).
- 05 grep reasons re-checked: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | grep -c .` -> `38` (same as 05); `git diff --stat 4fa20f1 8d4ad0b -- ccbot/ scripts/ config/ | wc -l` -> `0`.
- 05 Deviations 1-4 accepted: parent run at b7137b8 differs from 4fa20f1 only in work/ and logs/; file count re-run in a worktree; the exit-2 SETUP attempt is not evidence and is named; the docstring wrap is line length only.
- Data-hole edges: not applicable (no data window; tooling tests only). RI-012: the new asserts are `re.fullmatch` per line (`_expect`) and whole-line `startswith` on the runner's own output; no code classifying text was added or changed, so no new negative text test is due. Item 062: no simulator/replay of the bot's rule.
- check_handoff re-run (main checkout, read-only):
```
$ python3 scripts/check_handoff.py 132; echo "exit $?"
sources count (unique URLs in 01-research.md): 4
fact-check rows: 46
totals line: 46 rows -> 43 as-is, 3 fixed, 0 removed
PASS
exit 0
```

## Tests re-run (output)
Full suite at 061b225, in my worktree:
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -rfE -p no:cacheprovider
(assertion lines of the one failure that are not complete/LEGACY/none)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             131: in progress (FULL: next 05)
E             132: in progress (FULL: next 06)
E             133: in progress (FULL: next 05)
E             134: in progress (FULL: next 05)
E             135: in progress (FULL: next 05)
E             136: in progress (FULL: next 05)
E             137: in progress (FULL: next 05)
E             138: in progress (FULL: next 05)
E             139: in progress (FULL: next 04)
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1552 passed, 1 skipped in 277.24s (0:04:37)
exit 1
```
Failing ids: {`tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`}, the same set as 05's parent run (Test 1) and 05's build run; its entries are the branch's pre-existing ones (122 I3 FAIL / LOOP LIMIT, 083 RULE NOT SEEN, ab4effa UNTRACKED CHANGE from item 124 r1) plus in-progress items. None names 8d4ad0b or 061b225. Counts equal 05's `1 failed, 1552 passed, 1 skipped`.

Oldest-Python compile (items 027, 032): `which python3.10 python3.11` -> `/usr/bin/python3.11` (no python3.10); `python3 -m pytest -q -rs -p no:cacheprovider tests/test_safety.py::test_every_py_compiles_on_oldest_python` -> `1 passed in 0.23s` (ran, not skipped; main interpreter `python3 --version` -> `Python 3.13.18`).

Lister (item 125), `--check` on 05, in my worktree (05 identical to the main checkout's at 061b225):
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
The same two commands with `--check` on this 06 are pasted at the end of this section.

Mutant run 1 (own rows file `<scratch>/rows.json`, own runner, at 061b225 which holds the build and 05; each anchor counted 1 in scripts/mutants.py by `src.count` before the run: a1 1, a5 1, a1m 1, c-eq 1, c-lt 1, c-gt 1, c-notin 1, x-extra 1). Rows a1-c-notin repeat 04's rows; x-extra is my own extra row: the two-line `for x in extra:` / `_say(f"EXTRA {x}")` loop in main() replaced by `pass`, to check 02 FOR 2's claim that g2 pins the EXTRA lines for the first time. The env-check line is the first line of the fence (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/pyc-6ih4e972 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/pyc-6ih4e972
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 scripts/mutants.py --ref 061b225 --rows <scratch>/rows.json --paths tests/test_mutants.py --scratch <scratch>/runs; echo "exit $?"
REF 061b225 = 061b225b2050dd4bcacad1790f85aa944c20d75e
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 061b225b2050:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 061b225b2050:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 061b225b2050:tests/conftest.py
FILE tests/test_mutants.py sha256 da173548fc1725c4e02d1ffe33ffa1117e9527c7382cc2ca3ed4c9045a007161 == 061b225b2050:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-base-hbgednnh
BASE exit 0 | 65 ids | 061b225b2050 | 65 passed, 0 skipped
a1 KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-0-9jv_2s2r
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
a5 KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-1-64yhyu3r
    FAILED tests.test_mutants::test_d2_stale_pyproject_stops_before_base
RESTORED scripts/mutants.py sha256 80df09b6c7b9
a1m SURVIVED | 0 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-2-egj6984y
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-eq KILLED | 11 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-3-r9amw7xi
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
c-lt KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-4-wmqxx_8d
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-gt KILLED | 2 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-5-ww0wkw3c
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
c-notin KILLED | 33 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-6-r5aq5ug_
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
x-extra KILLED | 1 failed of 65 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs/tmpj7o08apg/pyc-7-qer6bfqx
    FAILED tests.test_mutants::test_g2_same_count_other_ids_is_ids_changed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 8
exit 0
```

Mutant base: 65 ids at 061b225b2050
Mutant rows: 8

| Key or row | Runner id | Edit (scripts/mutants.py) | Expected (04) | Measured | Result |
|---|---|---|---|---|---|
| a1 | a1 | `if set(results) != set(base):` -> `if len(results) != len(base):` | KILLED by test_g2 (1 of 65) | 1 failed of 65: test_g2_same_count_other_ids_is_ids_changed | KILLED |
| a5 | a5 | `("conftest.py", "pyproject.toml")` -> `("conftest.py",)` | KILLED by test_d2 (1 of 65) | 1 failed of 65: test_d2_stale_pyproject_stops_before_base | KILLED |
| a1m | a1m | -> `if set(base) - set(results):` (information only) | SURVIVED | 0 failed of 65 | SURVIVED |
| _row_verdict/cmp@+12.1:eq | c-eq | `!=` -> `==` | KILLED, test_a and others | 11 failed of 65, incl. test_a, test_g, test_g2 | KILLED |
| _row_verdict/cmp@+12.1:lt | c-lt | `!=` -> `<` | KILLED, test_g2 only | 1 failed of 65: test_g2 | KILLED |
| _row_verdict/cmp@+12.1:gt | c-gt | `!=` -> `>` | KILLED, test_g and test_g2 | 2 failed of 65: test_g2, test_g | KILLED |
| _probed_files/cmp@+22.1:not-in | c-notin | `.name in` -> `.name not in` | KILLED, most head-asserting cases | 33 failed of 65, incl. test_a, test_d2, test_g2 | KILLED |
| x-extra (I3 extra) | x-extra | EXTRA print loop in main() -> `pass` | not in 04; I3 expects test_g2 only | 1 failed of 65: test_g2 | KILLED |

Every row equals 04's derived result and I2's run (05's runner printed `ROWS 7` with the same verdicts and failed-id lists at 8d4ad0b). a1m SURVIVED as planned (information only): no case has a row that only adds ids; I2's follow-up proposal (a "+0 / extra-only" case, e.g. a row appending `def test_g3():`, expected `IDS CHANGED (-0 +1)`) stands and does not block 132.

Mutant run 2 (guardrail would have caught the original error; a before-the-fix probe, not build evidence: 4fa20f1 holds no 132 code, and run 1 is the build evidence): the same a1 and a5 rows at the parent 4fa20f1 (before g2/d2), from `<scratch>/rows-parent.json`, same pyc dir and env line as run 1:
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 scripts/mutants.py --ref 4fa20f1 --rows <scratch>/rows-parent.json --paths tests/test_mutants.py --scratch <scratch>/runs-parent; echo "exit $?"
REF 4fa20f1 = 4fa20f15cc4c556aa5bada997a29b1f686d74679
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 4fa20f15cc4c:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 4fa20f15cc4c:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 4fa20f15cc4c:tests/conftest.py
FILE tests/test_mutants.py sha256 734fb068fb2fab6c9e293d9d6f50538dc32fc297b32c9c4effcb0e05036c0156 == 4fa20f15cc4c:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs-parent/tmpmz_xbofq/pyc-base-kmo2z4md
BASE exit 0 | 63 ids | 4fa20f15cc4c | 63 passed, 0 skipped
a1 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs-parent/tmpmz_xbofq/pyc-0-_dmpawx0
RESTORED scripts/mutants.py sha256 80df09b6c7b9
a5 SURVIVED | 0 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-132-r1-s5cpw7nm/runs-parent/tmpmz_xbofq/pyc-1-rqczjnxb
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 2
exit 0
```

Mutant base: 63 ids at 4fa20f15cc4c
Mutant rows: 2

| Key or row | Runner id | Edit (scripts/mutants.py) | Expected | Measured at parent 4fa20f1 | Result |
|---|---|---|---|---|---|
| a1 (parent) | a1 | `set(...)` -> `len(...)` at L242 | SURVIVED (A1's 124 finding) | 0 failed of 63 | SURVIVED |
| a5 (parent) | a5 | tuple without pyproject.toml at L120 | SURVIVED (A1's 124 finding) | 0 failed of 63 | SURVIVED |

So the original error (A1's a1/a5 SURVIVED at 8634ca6) reproduces at the parent and is killed at the build by exactly the two new tests: the guardrail would have caught it.

BUG checks (step 3): fix and guardrail are the same thing here (the request's guardrail is "cases g2 and d2; mutant table shows a1 and a5 KILLED"); both are in place (run 1) and would have caught the original error (run 2). RI-001 feasibility: anchor counts (1 each) and the 65/63 id counts are printed by the runner, not typed; 03 S7's 63 + 2 = 65 matches both BASE lines. RI-002 "put back a removed default": no default was removed by this item (tests only, no `else 0`-style fallback in the diff); the equivalent put-back check is run 2 (the pre-fix tests) and rows a1/a5 (the pre-fix code shapes), done in scratch worktrees made by the runner, never in the repo. Rule text: no person-facing rule changed; the module docstring clause was changed in the same commit as d2.

Lister `--check` on this 06 (run from my worktree, after the mutant tables above were written; both exit 0):
```
$ python3 scripts/conjuncts.py scripts/mutants.py _row_verdict --lines 242-242 --check /home/claude/cover-calls/work/132/06-verification.md; echo "exit $?"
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
$ python3 scripts/conjuncts.py scripts/mutants.py _probed_files --lines 120-120 --check /home/claude/cover-calls/work/132/06-verification.md; echo "exit $?"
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

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 4fa20f1 061b225 -- . ':!work' ':!logs'` lists tests/test_mutants.py only; no TRIGGER file or TRIGGER_DIRS path)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001 (ESCALATED: every count here is printed by a command - anchors by src.count, BASE 65/63 and ROWS 8/2 by the runner, CONJUNCTS/CHECK by conjuncts.py, 38 by grep -c; none typed), RI-014 (OPEN: the new cases build their own fixture repos; runner uses a worktree of a committed sha; `git rev-parse --is-shallow-repository` -> `false`), RI-016 (OPEN: two shared-runner runs, each with sha256 per probed file vs the commit, BASE exit 0, same id count per row; Mutant base lines copied from the fenced BASE lines), RI-017 (OPEN: no shared log edited by hand; log line by `--log`, commit by commit_step.py). Also GUARDED entries touching this item: RI-002 (no value defaulted; skips/ids copied), RI-006 (no typed totals), RI-007 (build committed with 05; runs at commits holding 05; no UNTRACKED CHANGE for 8d4ad0b/061b225), RI-009 (own mkdtemp dir, worktree inside it, no git stash, main checkout untouched except this file and the log line), RI-010 (lister --check on 05 and on 06), RI-012 (fullmatch and whole-line prefix only; no text classifier changed), RI-015 (env line `True <pyc dir>` pasted above the mutant results; every run with both variables).

## Pipeline line (step 2)
check_pipeline line: `132: awaiting A1 (FULL)`

Run from the main checkout after 06, the `--log I3` line (`00:07 | I3 | 132 | PASS | sent to audit: yes`, exit 0) and 07 were written: `python3 scripts/check_pipeline.py; echo "exit $?"` -> exit 1; its other non-none entries are other items (`AWAITING A1: 132`, `INCOMPLETE: 131 (no log line for I2; ...)` for the item being built in parallel, and the branch entries listed under Tests re-run); `STASH: none`, `SKIPPED: none`; no `UNTRACKED CHANGE` names 8d4ad0b or 061b225.

## Sent back / sent to Audit
PASS round 1. Sent back to: none. Sent to Audit: yes (work/132/07-audit-task.md).
