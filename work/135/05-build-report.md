# 05 Build report - 135
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i2-builder.md` and `.claude/commands/run-item.md` read in this checkout. Base: 8960376 (HEAD at start, items 131 and 132 built on it). Every pytest, measure and mutant run sets `PYTHONDONTWRITEBYTECODE=1` and a `PYTHONPYCACHEPREFIX=<scratch>/pyc-*` dir made by mkdtemp inside the scratch dir, on the command itself (`<scratch>` = the path above). No worktree of my own: scripts/mutants.py made its own under `<scratch>/runs/`.

Commit order (item 053): the test change was committed together with a draft of this file as 6f2550c (`python3 scripts/commit_step.py --trailer ... --trailer ... 135 "Item 135: I2 build (ADDED: tag and count pins, diff env any-value test) with 05 draft" tests/test_pipeline_check.py work/135/05-build-report.md`, 0 log lines), parent 8960376. The mutant run is at 6f2550c. This full 05 and the I2 log line are the second commit.

## Changes made (file: what changed)
- tests/test_pipeline_check.py (the only code file; no scripts/ edit):
  - `test_added_docstrings`: the loop also appends each joined `text` to `texts`. After the two kept `items` asserts: `added` (texts starting `ADDED:`), `guards` (those containing `not computed`), `assert len(added) == 9, added` (04 C1), `assert len(guards) == 8, guards`, `assert all(t.endswith(("(item 117)", "(item 121)")) for t in added), added`. Docstring gains "every `ADDED:` line it prints (9 today) ends in `(item 117)` or `(item 121)`, and 8 of them are `not computed` guards, tagged or not (item 135)." The 9 and 8 were written only after Test 1 measured them.
  - New `test_added_diff_env_any_value_not_computed` right after `test_added_pathspec_env_any_value_not_computed`, under `# Item 135: "any value" pin for the 117 diff env loop (RI-012, A1 127 F-2).`; parametrize `("var, value")` over the 4 pairs, ids `ext-zero`, `ext-empty`, `opts-zero`, `opts-empty`; no `@NO_GIT`; `_no_env121`, `setenv(var, value)`, `_git` -> `_raise_git`; `main([...]) == 1` and the exact line `f"ADDED: not computed ({var} set) (item 117)\n"`. Docstring word for word from 03 step 3 (no claim on how git parses either variable).

```
$ git diff --stat 8960376 6f2550c
 tests/test_pipeline_check.py | 27 ++++++++++++++++++++++++++-
 work/135/05-build-report.md  |  7 +++++++
 2 files changed, 33 insertions(+), 1 deletion(-)
```
No new line is over 120 chars (`git diff -U0 tests/test_pipeline_check.py | grep '^+' | awk 'length > 121'` printed nothing, run before the commit).

File count (step 4), run in the main checkout before the build commit 6f2550c:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
```
1 file changed, made by this round; no listed path from another item.

## Connectivity check
- [x] every new function/rule is used: the new test (4 ids) is collected (selection 76 -> 80, Test 4) and is the named killer of D-nonempty, D-notx, D-notzero, D-var; the three new asserts in `test_added_docstrings` kill MNEW-untagged, MNEW-items, MNEW-reworded, M-2251, M-2251-prefix, M-prefix (mutant table). No helper added; `_no_env121`, `_raise_git`, `CALLS` reused.
- [x] every input has a source, every output has a consumer: inputs are the AST of scripts/check_pipeline.py and the monkeypatched env; outputs are pytest pass/fail, read by the suite and by scripts/mutants.py.
- [x] every branch ends in a defined result: diff env var set to `0`/`""` -> exit 1 + named line (4 ids); unset -> pinned by the `_no_env121` tests (c-notin row fails 34 ids); a git call on the refused path -> `_raise_git` raises (fails closed). A print text the walk cannot read (Name, t-string, field-first f-string) is not selected: residuals R-1, R-2, R-4, not a pass.
- [x] no leftover TODOs or unused files: `grep -n "TODO" tests/test_pipeline_check.py` printed nothing; rows.json and measure.py live in the scratch dir only.

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | grep -c .` -> `38`; none is new or changed (`git diff --stat 8960376 6f2550c -- ccbot/ | wc -l` -> `0`). No dataclass field and no `>`/`<` test added; the new asserts are `==` on counts, exit code and whole output, and `endswith` on whole texts.

Rules branch (item 113): `git branch -r --no-merged HEAD` printed `origin/claude/project-thread-f64g3k` and `origin/daily-fixes/2026-11-26` (check_pipeline: "items none; merges cleanly"; neither is this branch). `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`:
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
Test 1 (04 Tests 1, RI-001), measure first, on the shipped code at 8960376 before any edit, with the test's own walk (`<scratch>/measure.py`, the same filter as the test, plus the line number):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-m9wqtifi python3 <scratch>/measure.py scripts/check_pipeline.py
func 1
L2214: ''
L2232: 'ADDED: open-branch check not computed () (item 117)'
L2236: 'ADDED: not computed () (item 117)'
L2239: 'ADDED: not computed (shallow clone; run git fetch --unshallow) (item 117)'
L2251: 'ADDED: 0 open branches; diff not run (item 117)'
L2262: ': k =  (bases )'
L2219: 'ADDED: not computed ( set) (item 117)'
L2223: 'ADDED: not computed ( set) (item 121)'
L2227: 'ADDED: not computed (path  is a glob or pathspec magic; give literal paths or directories) (item 121)'
L2244: 'ADDED: not computed () (item 117)'
L2247: 'ADDED: not computed (path  matches no file in HEAD) (item 117)'
L2257: ': not computed ()'
L2264: '  :: '
prints 13 added 9 guards 8
all tagged True
```
13 prints, 9 `ADDED:`, 8 guards, as 03/04 derived; the L2227-2228 text ends `(item 121)` (01 F17 sub-claim holds). Only then were `9` and `8` written.

Test 2 (04 Tests 2), runner env:
```
$ env | grep -c -e GIT_EXTERNAL_DIFF -e GIT_DIFF_OPTS; echo "grep exit $?"
0
grep exit 1
```

Test 3 (04 Tests 3), live re-measure of the new docstring's citation, main checkout at 8960376 (`git rev-parse --is-shallow-repository` -> `false`, so `HEAD~5` exists):
```
$ git --version
git version 2.43.0
$ F="--no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 HEAD~5 HEAD -- scripts tests"
unset:   $ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS git diff $F | sha256sum
29c58c8e03b9ad2b8e1e0d95b79a1a40dffed3ece1823821e72bed6809d83420  -
         $ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS git diff $F | wc -c
5418
EXT="":  $ GIT_EXTERNAL_DIFF= git diff $F | sha256sum
29c58c8e03b9ad2b8e1e0d95b79a1a40dffed3ece1823821e72bed6809d83420  -
EXT=0:   $ GIT_EXTERNAL_DIFF=0 git diff $F | sha256sum
29c58c8e03b9ad2b8e1e0d95b79a1a40dffed3ece1823821e72bed6809d83420  -
OPTS="": $ GIT_DIFF_OPTS= git diff $F | sha256sum
29c58c8e03b9ad2b8e1e0d95b79a1a40dffed3ece1823821e72bed6809d83420  -
OPTS=0:  $ GIT_DIFF_OPTS=0 git diff $F | sha256sum
29c58c8e03b9ad2b8e1e0d95b79a1a40dffed3ece1823821e72bed6809d83420  -
```
5 equal hashes, non-empty output (5418 bytes). The docstring citation holds; no Deviation.

Test 4 (04 Tests 4), selection count from pytest's own lines:
```
before (8960376, unedited):
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3 -m pytest -q -p no:cacheprovider --collect-only tests/ -k "test_added_ or census or research_handoff or repo_paths" | tail -1
76/1561 tests collected (1485 deselected) in 2.96s
after (edited file, same command):
80/1565 tests collected (1485 deselected) in 2.89s
```
76 -> 80, the 4 new ids. The mutant runner's BASE on tests/test_pipeline_check.py alone also collects 80 (all 80 are in that file).

Test 5 (04 Tests 5), targeted run and py_compile, edited file:
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_docstrings or test_added_diff_env" -v | tail -3
tests/test_pipeline_check.py .......                                     [100%]

====================== 7 passed, 803 deselected in 1.57s =======================
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3.11 -m py_compile tests/test_pipeline_check.py; echo "py_compile exit $?"
py_compile exit 0
$ python3.11 --version
Python 3.11.18
```
(7 = `test_added_docstrings` + 2 `"x"` ids + 4 new ids. A targeted check only; the `Suite:` line below is the full suite.)

Full suite at the build commit 6f2550c, main checkout, from the repo root:
```
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-<new> python3 -m pytest -q -rfE -p no:cacheprovider; echo "exit $?"
(assertion lines of the one failure, filtered to entries not complete/LEGACY/none)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             131: in progress (FULL: next 06)
E             133: in progress (FULL: next 05)
E             134: in progress (FULL: next 05)
E             135: in progress (FULL: next 06)
E             136: in progress (FULL: next 05)
E             137: in progress (FULL: next 05)
E             138: in progress (FULL: next 05)
E             139: in progress (FULL: next 05)
E             OPEN BRANCHES (not merged into HEAD):
E             I3 FAIL: 122
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: 135 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1563 passed, 1 skipped in 290.64s (0:04:50)
exit 1
```
Suite: 1 failed, 1563 passed, 1 skipped in 290.64s (0:04:50)

The one failing id is `tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`, the same failing id as the parent's I2 run (131's I2 log line at 8960376: `tests 1 failed, 1559 passed, 1 skipped`; 1559 + 4 new ids = 1563). Its entries are not defects of this build (item 071): 122 I3 FAIL / LOOP LIMIT, 083 RULE NOT SEEN and the ab4effa UNTRACKED CHANGE are on the branch before this build; `INCOMPLETE: 135 (...)` is this item between its two commits (the draft 05 had no `Mutant base:`/`Mutant rows:` and no I2 log line yet), cleared by this commit and `--log`. No transient entry for another item's uncommitted step file appeared (`git status --short` after the run printed nothing). `test_git_call_census` passed unchanged (in BASE's 80 ids and not in the failure list).

`python3 scripts/check_pipeline.py` after the suite, before this file was finished (exit 1), lines not complete/LEGACY/none: the same entries as above, plus `OPEN BRANCHES` naming `origin/claude/project-thread-f64g3k: items none; merges cleanly` and `origin/daily-fixes/2026-11-26: items none; merges cleanly`, and the LOG TIME / LOG BATCH not-checked notes for 048/083/054-060. No `UNTRACKED CHANGE` names 6f2550c.

Compound checks (04 Guardrail tests, item 125), main checkout (scripts/check_pipeline.py identical at 6f2550c and 8960376):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py added_report --lines 2217-2220; echo "exit $?"
added_report/cmp@+20.1:not-in var in os.environ
NOT LISTED other-call 1
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 1
exit 0
```
Same command with `--check work/135/05-build-report.md` (run after the mutant table below was in this file):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py added_report --lines 2217-2220 --check work/135/05-build-report.md; echo "exit $?"
added_report/cmp@+20.1:not-in var in os.environ
NOT LISTED other-call 1
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
```

The key gets row `c-notin`. NOT LISTED: other-call 1 = the `print` Call at L2219, pinned by the exact-output asserts of the 2 `"x"` ids and the 4 new ids (none: a changed text fails them); int-constant 1 = `return 1` at L2220, pinned by `== 1` in the same 6 ids (none: any other value fails them). The D-* rows are hand rows (value-reading rewrites the lister does not list).

Test 7 (04 Tests 7), mutant run at the build+05 commit 6f2550c. Rows file `<scratch>/rows.json` built by `<scratch>/mkrows.py`; every anchor counted 1 in scripts/check_pipeline.py by `src.count(anchor)` before the run (all 13 rows: `anchor count 1`). Guard rows insert `if any(chr(0) in p for p in paths): print(<text>); return 1` right after `paths = args[2:]`. Env line (item 107) first:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/pyc-ib1hmzl0 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/pyc-ib1hmzl0
$ env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-ib1hmzl0 python3 scripts/mutants.py --ref 6f2550c --rows <scratch>/rows.json --paths tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths" --scratch <scratch>/runs; echo "exit $?"
REF 6f2550c = 6f2550c78e4ed918f4ff7e1eb2ff4991d5fcc871
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 6f2550c78e4e:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == 6f2550c78e4e:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 6f2550c78e4e:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5f8d239f8bd85b1a93ae98a5a5897b644996d71a43eed20ac3011ef8563febdf == 6f2550c78e4e:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k test_added_ or census or research_handoff or repo_paths
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-base-r_5hxjn7
BASE exit 0 | 80 ids | 6f2550c78e4e | 80 passed, 0 skipped
MNEW-untagged KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-0-5ma2n2_g
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
MNEW-items KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-1-tdy_3jp4
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
MNEW-reworded KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-2-yirpp2bk
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
M-2251 KILLED | 2 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-3-fc5ru8o7
    FAILED tests.test_pipeline_check::test_added_docstrings
    FAILED tests.test_pipeline_check::test_added_no_open_branches
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
M-2251-prefix KILLED | 2 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-4-tlax9ymy
    FAILED tests.test_pipeline_check::test_added_docstrings
    FAILED tests.test_pipeline_check::test_added_no_open_branches
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
M-prefix KILLED | 2 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-5-6oqaw_mk
    FAILED tests.test_pipeline_check::test_added_docstrings
    FAILED tests.test_pipeline_check::test_added_shallow_not_computed
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-nonempty KILLED | 2 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-6-5n6srpta
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-notx KILLED | 4 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-7-a9lxyzzj
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-zero]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-notzero KILLED | 2 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-8-efa0k24w
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-zero]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
D-var KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-9-yn4l3_ps
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
c-notin KILLED | 34 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-10-cmg58arq
    FAILED tests.test_pipeline_check::test_added_branch_read_fails
    FAILED tests.test_pipeline_check::test_added_confirm_not_computed_line_counts
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[ext-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-empty]
    FAILED tests.test_pipeline_check::test_added_diff_env_any_value_not_computed[opts-zero]
    FAILED tests.test_pipeline_check::test_added_diff_env_not_computed[GIT_DIFF_OPTS]
    FAILED tests.test_pipeline_check::test_added_diff_env_not_computed[GIT_EXTERNAL_DIFF]
    FAILED tests.test_pipeline_check::test_added_directory_path_counts
    FAILED tests.test_pipeline_check::test_added_empty_or_outside_path_not_computed[empty]
    FAILED tests.test_pipeline_check::test_added_empty_or_outside_path_not_computed[outside]
    FAILED tests.test_pipeline_check::test_added_glob_after_literal_path_not_computed
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[bracket]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[bslash]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[exclude]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[qmark]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[star]
    FAILED tests.test_pipeline_check::test_added_glob_or_magic_path_not_computed[top]
    FAILED tests.test_pipeline_check::test_added_lists_main_when_head_behind
    FAILED tests.test_pipeline_check::test_added_new_line_counts_1
    FAILED tests.test_pipeline_check::test_added_no_open_branches
    FAILED tests.test_pipeline_check::test_added_path_matching_nothing_not_computed
    FAILED tests.test_pipeline_check::test_added_pathspec_env_any_value_not_computed[empty]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_any_value_not_computed[zero]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_GLOB_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_pathspec_env_not_computed[GIT_NOGLOB_PATHSPECS]
    FAILED tests.test_pipeline_check::test_added_real_path_args_pass_precheck[colon-inside]
    FAILED tests.test_pipeline_check::test_added_real_path_args_pass_precheck[scripts]
    FAILED tests.test_pipeline_check::test_added_real_path_args_pass_precheck[tests]
    FAILED tests.test_pipeline_check::test_added_shallow_not_computed
    FAILED tests.test_pipeline_check::test_added_single_branch_not_computed
    FAILED tests.test_pipeline_check::test_added_unrelated_history_not_computed
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
MNEW-130 KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-11-xphk582o
    FAILED tests.test_pipeline_check::test_added_docstrings
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
A-nonempty KILLED | 1 failed of 80 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-135-r1-mcrc19b8/runs/tmp3mg539vl/pyc-12-tzjyb2ro
    FAILED tests.test_pipeline_check::test_added_pathspec_env_any_value_not_computed[empty]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 13
exit 0
```

Mutant base: 80 ids at 6f2550c78e4e
Mutant rows: 13

| Key or row | Runner id | Edit (scripts/check_pipeline.py) | Expected (04) | Measured | Result |
|---|---|---|---|---|---|
| MNEW-untagged | MNEW-untagged | new guard `print("ADDED: not computed (nul path)")` | test_added_docstrings | 1 of 80: test_added_docstrings | KILLED |
| MNEW-items | MNEW-items | new guard `... (nul path) (items 117, 130)` | test_added_docstrings | 1 of 80: test_added_docstrings | KILLED |
| MNEW-reworded | MNEW-reworded | new guard `print("ADDED: cannot compute (nul path)")` | test_added_docstrings | 1 of 80: test_added_docstrings | KILLED |
| M-2251 | M-2251 | L2251 ` (item 117)` removed | test_added_docstrings, test_added_no_open_branches | 2 of 80: the same two | KILLED |
| M-2251-prefix | M-2251-prefix | L2251 `ADDED: ` removed | test_added_docstrings (`len(added)`), test_added_no_open_branches | 2 of 80: the same two | KILLED |
| M-prefix | M-prefix | L2239 `ADDED: ` removed | test_added_docstrings (`len(guards)`), plus the shallow exact-output test if selected | 2 of 80: test_added_docstrings, test_added_shallow_not_computed | KILLED |
| D-nonempty | D-nonempty | L2218 -> `if os.environ.get(var):` | [ext-empty], [opts-empty] | 2 of 80: [ext-empty], [opts-empty] | KILLED |
| D-notx | D-notx | L2218 -> `os.environ.get(var) not in (None, "", "0")` | all 4 new ids | 4 of 80: all 4 new ids | KILLED |
| D-notzero | D-notzero | L2218 -> `os.environ.get(var) not in (None, "0")` | [ext-zero], [opts-zero] | 2 of 80: [ext-zero], [opts-zero] | KILLED |
| D-var | D-var | L2218 -> `(var in os.environ) if var == "GIT_EXTERNAL_DIFF" else os.environ.get(var)` | [opts-empty] | 1 of 80: [opts-empty] | KILLED |
| added_report/cmp@+20.1:not-in | c-notin | L2218 `var in os.environ` -> `var not in os.environ` | the `"x"` ids, the new ids and every `_no_env121` test | 34 of 80, incl. 2 `"x"` ids, 4 new ids, all glob/pathspec ids | KILLED |
| MNEW-130 | MNEW-130 | new guard `... (nul path) (item 130)` | test_added_docstrings (as in 127) | 1 of 80: test_added_docstrings | KILLED |
| A-nonempty | A-nonempty | L2222 (pathspec loop) -> `if os.environ.get(var):` | test_added_pathspec_env_any_value_not_computed[empty] (as in 127) | 1 of 80: [empty] | KILLED |

Done (request): MNEW-untagged, MNEW-items, D-nonempty and D-notx are KILLED by `test_added_docstrings` and `test_added_diff_env_any_value_not_computed[*]`. Every row's failed ids equal the ids 04 names for it; the only extra is M-prefix's `test_added_shallow_not_computed`, which 04 foresaw ("the shallow exact-output test if selected"). BASE exit 0, same 80 ids per row (no IDS CHANGED), every row RESTORED with the build's sha256.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 8960376 6f2550c` lists tests/test_pipeline_check.py and work/135/05-build-report.md only; no TRIGGER file).

## Deviations from plan
None in code or expectations; every measured result equals 04's derived result. Notes: the guard mutants (MNEW-*) are inserted after `paths = args[2:]` rather than just before the branch read (the branch-read call line occurs 3 times in check_pipeline.py, so it is not a unique anchor); position does not matter to the AST walk and the guard never fires on a test path (no NUL in any test argument) (every other id passed in those rows).

## Recurring issues checked (item 013)
Read logs/recurring-issues.md first. Open or ESCALATED entries:
RI-001: ESCALATED, unchanged (9, 8 measured by the test's own walk before written; 4 of 4 by the new test; 76 -> 80 from pytest; anchors by `src.count`; BASE 80 and ROWS 13 copied from the runner)
RI-014: OPEN, unchanged (the new ids stub git; the live hash check ran outside any test on a non-shallow checkout)
RI-016: OPEN, held (scripts/mutants.py: sha256 vs build, BASE exit 0, same 80 ids per row)
RI-017: OPEN, not touched (no shared log edited by hand; log line by `--log`, commit by commit_step.py)
GUARDED entries that touch this item:
RI-002: GUARDED, held (an unreadable print text is a named residual, never a pass)
RI-006 / RI-010: GUARDED, held (no typed totals; conjuncts key has its row; NOT LISTED kinds mapped)
RI-007: GUARDED, held (code committed together with 05 in 6f2550c; mutants run only at that sha)
RI-008: GUARDED, held (py_compile on 3.11)
RI-009: GUARDED, held (own mkdtemp dir; no git stash; no other item's file touched)
RI-012: GUARDED, held (both edges now pinned: `0`/`""` values and untagged/reworded prints)
RI-015: GUARDED, held (`True <pyc dir>` env line above the mutant results; every run with both variables)
RI-003, RI-004, RI-005, RI-011, RI-013: checked, not touched.

Residuals carried to I3/A1 (not fixed, 04 Expected result): R-1 `print(msg)` guard; R-2 t-string guard (3.14); R-3 `sys.stdout.write`/`logging` guard; R-4 f-string starting with a field; R-5 docstring guard list names no clause for L2244; R-6 over-refusal of both diff vars (the person's choice); R-7 on Windows an empty value may unset the variable, so the `empty` ids (135 and 127) fail closed there.
