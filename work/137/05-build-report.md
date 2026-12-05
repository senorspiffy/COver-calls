# 05 Build report - 137
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i2-builder.md` and `.claude/commands/run-item.md` read in this checkout. Base: 9ba1fad (HEAD at start; items 132, 131, 135 built on it). `<scratch>` = the path above. Pyc dirs, all made by mkdtemp inside it: `<scratch>/pyc-r_aap8r0` (T1, T3 first run, collect-only counts), then `<scratch>/pyc-yaph61ag` (made new after T3's second run, which by plan ran without PYTHONDONTWRITEBYTECODE; used for both mutant runs and the full suite). Worktrees of my own: `<scratch>/wt-parent` (9ba1fad) and `<scratch>/wt-build` (1e7e209), both `git worktree add --detach`, for T2's N and T6. scripts/mutants.py made its own worktrees under `<scratch>/runs/`.

Commit order (item 053): the 3 test files were committed together with a draft of this file as 1e7e209 (`python3 scripts/commit_step.py --trailer ... --trailer ... 137 "Item 137: I2 build (own-agent loop count test, no_child_bytecode fixture and pins) with 05 draft" tests/conftest.py tests/test_pipeline_check.py tests/test_stale_bytecode.py work/137/05-build-report.md`), parent 9ba1fad. Both mutant runs and T6's build run are at 1e7e209. This full 05 and the I2 log line are the second commit.

## Changes made (file: what changed)
- tests/test_pipeline_check.py: new `test_loop_log_counts_own_agent_only(tmp_path)` right after `test_loop_log_i3_covered_by_round_line` (now at L8118; 04's L8093 moved by 131/135). Docstring word for word from 04 Files 1. Case a: `_loop_log_item(tmp_path / "a", 3)` + 2 `_log_line(..., "I3", FIELDS["I3"])`, `_log(... "I3" ...) == (0, "")`, `_written(... "I3" ...)`. Case b mirror with `agent="I3"` + 2 I2 lines, `--log I2`. Not parametrized, no step files.
- tests/conftest.py: after `no_network`, the 4-line comment from 04 Files 2 (word for word) and `@pytest.fixture(autouse=True) def no_child_bytecode(monkeypatch): monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")`. Function-scoped. The comment holds neither mutant anchor (each anchor counted once in the file, below).
- tests/test_stale_bytecode.py: module docstring gains the 137 line (wrapped onto two lines to stay within 120 chars); `import re`; `from conftest import REPO`; helper `_child_flag(env, *pre)` (runs `[sys.executable, *pre, "-c", "import sys; print(sys.dont_write_bytecode)"]`, returns stdout stripped); `test_children_get_no_bytecode_env` (4 whole-value asserts: None -> "True", `{**os.environ, "X137": "1"}` -> "True", `-I` -> "False", `-E` -> "False"); `test_conftest_sets_no_bytecode_without_outer_env(tmp_path)` (`_env(PYTHONPYCACHEPREFIX=<tmp>/pyc)`, `PYTEST_PLUGINS` popped, prefix dir made, child `python3 -B -m pytest -q -p no:cacheprovider --rootdir=REPO tests/test_stale_bytecode.py::test_children_get_no_bytecode_env`, cwd REPO, timeout 120; `returncode == 0` and the last non-empty stdout line fullmatches `1 passed in [0-9.]+s`).

```
$ git diff --stat 9ba1fad 1e7e209
 tests/conftest.py            |  9 +++++++++
 tests/test_pipeline_check.py | 16 ++++++++++++++++
 tests/test_stale_bytecode.py | 35 ++++++++++++++++++++++++++++++++++-
 work/137/05-build-report.md  |  9 +++++++++
 4 files changed, 68 insertions(+), 1 deletion(-)
```
No new line over 120 chars: `git diff -U0 tests/ | grep '^+' | awk 'length > 121'` printed nothing (run before the build commit, after rewrapping the one docstring line it first printed).

File count (step 4), run in the main checkout before the build commit 1e7e209:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/conftest.py
 M tests/test_pipeline_check.py
 M tests/test_stale_bytecode.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
3 files changed, all made by this round; no listed path from another item. Planned 3 (0 created, 3 changed); built 3 (0 created, 3 changed).

## Connectivity check
- [x] every new function/rule is used: `no_child_bytecode` is autouse (applies to every test; M-b4 shows the wrapper fails when it is not); `_child_flag` is called by `test_children_get_no_bytecode_env` (4 calls); `test_children_get_no_bytecode_env` is also the child target of the wrapper; `REPO` and `re` are used by the wrapper. Both new tests and the loop test are collected (suite 1563 -> 1566 passed; T2 selection 39 -> 40).
- [x] every input has a source, every output has a consumer: the fixture's env value is read by every child Python started with env=None or an os.environ copy (04 extra research 2: 12 sites); the tests' outputs are pytest pass/fail, read by the suite and by scripts/mutants.py.
- [x] every branch ends in a defined result: child started with `-I`/`-E` -> "False", pinned; wrapper child fails or prints no summary -> assert fails (an empty stdout gives IndexError on `[-1]`, also a test failure, never a pass); loop test: an all-agent or half count -> exit 2 refusal -> assert fails (T2).
- [x] no leftover TODOs or unused files: `grep -rn "TODO" tests/conftest.py tests/test_stale_bytecode.py` and `grep -n "TODO" tests/test_pipeline_check.py` printed nothing; rows files live in the scratch dir only.

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` -> `38`; none is new or changed (`git diff --stat HEAD -- ccbot/` printed nothing, run before the build commit; 1e7e209 touches tests/ and work/ only). No dataclass field and no `>`/`<` test added; new asserts are `==` on whole values and a `re.fullmatch`.

Rules branch (item 113): `git branch -r --no-merged HEAD` printed `origin/claude/project-thread-f64g3k` and `origin/daily-fixes/2026-11-26`; `python3 scripts/check_pipeline.py` printed `RULES BRANCH: none`. `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` ends `12 files changed, 522 insertions(+), 36 deletions(-)` (same as 135/05).

Spawn census limit (04 Guardrail tests, named, not tested): a future session- or module-scoped fixture that spawns a child Python would run outside the function-scoped `no_child_bytecode` and miss the variable.

## Test output (pasted, not summarized)
Env line (RI-015, item 107), for the pyc dir used by the mutant runs and the full suite:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-yaph61ag python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/pyc-yaph61ag
```
The first pyc dir gave the same form: `True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/pyc-r_aap8r0`.

T1 (04 T1):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-r_aap8r0 python3 -B -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py::test_loop_log_counts_own_agent_only
.                                                                        [100%]
1 passed in 3.43s
```

T3 (04 T3), with and without the outer variable:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-r_aap8r0 python3 -B -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_probe_guardrails.py
..........................                                               [100%]
26 passed in 25.94s
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_probe_guardrails.py
..........................                                               [100%]
26 passed in 11.57s
```

T2 subset count N (04 T2), collect-only on the parent worktree and on the build:
```
$ cd <scratch>/wt-parent   # 9ba1fad
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-r_aap8r0 python3 -B -m pytest --collect-only -q -p no:cacheprovider tests/test_pipeline_check.py -k "loop or round_unreadable_log_refused or untimed_refused_from_090"
39/810 tests collected (771 deselected) in 1.07s
$ cd /home/claude/cover-calls   # build files, before commit
$ (same command)
40/811 tests collected (771 deselected) in 1.05s
```
N = 39 measured on the parent (not copied from 130/06); BASE below has 40 = N + 1.

T2 mutants (04 T2), rows file `<scratch>/rows-t2.json` (anchor `if r[1] == agent) + 1`, counted once in scripts/check_pipeline.py by `str.count` before the run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-yaph61ag python3 scripts/mutants.py --ref 1e7e209 --rows <scratch>/rows-t2.json --paths tests/test_pipeline_check.py -k "loop or round_unreadable_log_refused or untimed_refused_from_090" --scratch <scratch>/runs
REF 1e7e209 = 1e7e20906c445ff99d2877829d4c466336378878
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 1e7e20906c44:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == 1e7e20906c44:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 1e7e20906c44:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 b4218600d1a55520be6b415e060c637f48c4f765b7e10e23d19bb661b77d4a45 == 1e7e20906c44:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k loop or round_unreadable_log_refused or untimed_refused_from_090
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmp8pzt2i6t/pyc-base-qj6e7wgn
BASE exit 0 | 40 ids | 1e7e20906c44 | 40 passed, 0 skipped
x-log-count-all-agents KILLED | 1 failed of 40 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmp8pzt2i6t/pyc-0-tosm21ue
    FAILED tests.test_pipeline_check::test_loop_log_counts_own_agent_only
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
x-half-i3 KILLED | 1 failed of 40 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmp8pzt2i6t/pyc-1-zfb4njtj
    FAILED tests.test_pipeline_check::test_loop_log_counts_own_agent_only
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
x-half-i2 KILLED | 1 failed of 40 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmp8pzt2i6t/pyc-2-91823mbu
    FAILED tests.test_pipeline_check::test_loop_log_counts_own_agent_only
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 3
exit 0
```

Mutant base: 40 ids at 1e7e20906c44
Mutant rows: 3

| Runner id | Edit (scripts/check_pipeline.py L1603) | Expected (04) | Measured | Result |
|---|---|---|---|---|
| x-log-count-all-agents | `if r[1] == agent) + 1` -> `) + 1` | test_loop_log_counts_own_agent_only (both cases refused) | 1 of 40: test_loop_log_counts_own_agent_only | KILLED |
| x-half-i3 | -> `if r[1] in ("I3", agent)) + 1` | test_loop_log_counts_own_agent_only (case b, I2 n = 6) | 1 of 40: test_loop_log_counts_own_agent_only | KILLED |
| x-half-i2 | -> `if r[1] in ("I2", agent)) + 1` | test_loop_log_counts_own_agent_only (case a, I3 n = 6) | 1 of 40: test_loop_log_counts_own_agent_only | KILLED |

Done line (a): x-log-count-all-agents is KILLED inside 130's own `-k` set by the new test. Note: in this set it is killed only by the new test (1 of 40); 04 allowed older tests to fail too, none did.

T4 mutants (04 T4), rows file `<scratch>/rows-t4.json` (each anchor counted once in tests/conftest.py by `str.count` before the run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-yaph61ag python3 scripts/mutants.py --ref 1e7e209 --rows <scratch>/rows-t4.json --paths tests/test_stale_bytecode.py tests/test_probe_guardrails.py --scratch <scratch>/runs
REF 1e7e209 = 1e7e20906c445ff99d2877829d4c466336378878
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 1e7e20906c44:pyproject.toml
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 1e7e20906c44:tests/conftest.py
FILE tests/test_probe_guardrails.py sha256 9ad71373f9adb740996d7754a1d432e8c836a42ac95584a1e324ebf346b3ab82 == 1e7e20906c44:tests/test_probe_guardrails.py
FILE tests/test_stale_bytecode.py sha256 0f4aae23186643b47d001885c21924586d516c5f07623bf457fc30ece8e8d61b == 1e7e20906c44:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py tests/test_probe_guardrails.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmpksd0s7fg/pyc-base-4jpvo3rp
BASE exit 0 | 26 ids | 1e7e20906c44 | 26 passed, 0 skipped
M-b1 KILLED | 1 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmpksd0s7fg/pyc-0-np56xi0b
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b2 KILLED | 2 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmpksd0s7fg/pyc-1-bf68f5uk
    FAILED tests.test_stale_bytecode::test_children_get_no_bytecode_env
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b3 KILLED | 1 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmpksd0s7fg/pyc-2-qb1if6wi
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b4 KILLED | 1 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-137-r1-_9bknujv/runs/tmpksd0s7fg/pyc-3-7_b8k2tr
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
ROWS 4
exit 0
```

Mutant base: 26 ids at 1e7e20906c44
Mutant rows: 4

| Runner id | Edit (tests/conftest.py) | Expected (04) | Measured | Result |
|---|---|---|---|---|
| M-b1 | `monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")` -> `pass` | wrapper only | 1 of 26: test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b2 | value `"1"` -> `""` | target + wrapper | 2 of 26: test_children_get_no_bytecode_env, test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b3 | name -> `PYTHONDONTWRITEBYTECODE_X` | wrapper only | 1 of 26: test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b4 | `@pytest.fixture(autouse=True)` -> `@pytest.fixture` | wrapper only | 1 of 26: test_conftest_sets_no_bytecode_without_outer_env | KILLED |

Every row's failed ids equal 04 Expected result 4. BASE exit 0, same ids per row, every row RESTORED with the build's sha256.

T6 (04 T6, Done line b), in my own worktrees, outer variables unset on purpose (plan), `-B` on the parent:
```
$ cd <scratch>/wt-parent   # 9ba1fad
$ rm -rf scripts/__pycache__ && git status --short --ignored scripts/; echo "pre-status exit $?"
pre-status exit 0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1563 passed, 1 skipped in 300.93s (0:05:00)
pytest exit 1
$ git status --short --ignored scripts/; echo "git exit $?"
!! scripts/__pycache__/
git exit 0
$ git status --short --ignored; echo "git exit $?"
!! scripts/__pycache__/
git exit 0
$ find . -name "*.pyc" -not -path "./.git/*"
./scripts/__pycache__/check_pipeline.cpython-313.pyc

$ cd <scratch>/wt-build   # 1e7e209
$ rm -rf scripts/__pycache__ && git status --short --ignored scripts/; echo "pre git exit $?"
pre git exit 0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1566 passed, 1 skipped in 214.56s (0:03:34)
pytest exit 1
$ git status --short --ignored scripts/; echo "git exit $?"
git exit 0
$ git status --short --ignored | grep -v "^!! .*pytest_cache"
(no output)
```
Parent: writer reproduced (`!! scripts/__pycache__/`, the RI-015 near miss). Build: no scripts/__pycache__ line and no ignored path anywhere in the worktree. Done line (b) holds. Seconds: parent 300.93s, build 214.56s; not comparable as a cost measure, because the parent run overlapped both mutant runs on the same machine and the build run ran alone. The recompile cost of check_pipeline.py in children is therefore not measured here (04: reported, not judged).

In both worktrees the one failure is `test_repo_pipeline_has_no_skipped_items`. Parent: `I3 FAIL: 122` and `UNTRACKED CHANGE: ab4effa ...` (pre-existing). Build: the same two plus `INCOMPLETE: 137 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))`, which is this item's own draft 05 mid-step.

T7 full suite (04 T7), main checkout at 1e7e209 (code = build; the draft 05 committed):
```
$ git status --short --ignored scripts/ tests/
!! scripts/__pycache__/
!! tests/__pycache__/
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-yaph61ag python3 -B -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1566 passed, 1 skipped in 289.75s (0:04:49)
pytest exit 1
```
The two `__pycache__` dirs in the main checkout were there before this run (status printed before the suite started); they come from earlier runs in this checkout, not from this build.
Failing lines in `test_repo_pipeline_has_no_skipped_items` (grep of `^E` lines): `I3 FAIL: 122`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, `UNTRACKED CHANGE: ab4effa ...` (all pre-existing, same as on the parent), and `INCOMPLETE: 137 (no log line for I2; 05 has no 'Mutant rows:' line ...; 05 has no 'Mutant base:' line ...)`, this item's own draft 05 before this commit. Per item 071 the 122 lines are expected, not a defect of this build. No transient entry for 131's or 135's uncommitted step files appeared (the test reads a detached worktree of HEAD).
Pass count: 1566 = parent 1563 + 3 (04 Expected result 6).

Suite: 1 failed, 1566 passed, 1 skipped in 289.75s (0:04:49)

```
$ python3 scripts/check_pipeline.py; echo "check_pipeline exit $?"   (selected lines)
131: in progress (FULL: next 07)
135: awaiting A1 (FULL)
137: in progress (FULL: next 06)
RULES BRANCH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 137 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
STASH: none
SKIPPED: none
check_pipeline exit 1
```
Run before this 05 was finished; the 137 INCOMPLETE line is this step in progress. 131 and 135 lines reflect the I3 agents' in-flight files in this checkout.

py_compile (RI-008); `python3.10` is absent (`which python3.11 python3.10` printed only `/usr/bin/python3.11`); compiled to a scratch cfile so nothing is written in tests/:
```
$ for f in tests/conftest.py tests/test_pipeline_check.py tests/test_stale_bytecode.py; do PYTHONDONTWRITEBYTECODE=1 python3.11 -c "import py_compile,sys; py_compile.compile(sys.argv[1], cfile='<scratch>/x.pyc', doraise=True); print('ok', sys.argv[1])" $f; done
ok tests/conftest.py
ok tests/test_pipeline_check.py
ok tests/test_stale_bytecode.py
```
Default `python3` is `Python 3.13.18` (`python3 --version`).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 9ba1fad 1e7e209` lists tests/conftest.py, tests/test_pipeline_check.py, tests/test_stale_bytecode.py and work/137/05-build-report.md only; no TRIGGER file).

## Deviations from plan
None in behaviour or expectations; every measured result equals 04's expected result. Small notes: (1) the four child calls in `test_children_get_no_bytecode_env` go through a 4-line helper `_child_flag` (same command, env and options as 04 lists), to avoid repeating the subprocess call 4 times; (2) the new docstring line in test_stale_bytecode.py is wrapped onto two lines (120-char limit), text unchanged; (3) T7 py_compile used `py_compile.compile(..., cfile=<scratch>)` instead of `python3.11 -m py_compile`, which would write a .pyc into tests/__pycache__; (4) T6 seconds are not a clean cost comparison (overlap with mutant runs, above).

## Recurring issues checked (item 013)
Read logs/recurring-issues.md first. Open or ESCALATED entries:
RI-001: ESCALATED, unchanged (loop rule 2 of 2 cases pinned by the new test; N = 39 and BASE 40/26 measured, ROWS 3/4 copied from the runner; no "always" claim; the session-fixture limit is named above)
RI-014: OPEN, unchanged (nothing depends on clone depth; T6 worktrees of a full clone)
RI-016: OPEN, held (scripts/mutants.py: sha256 vs build, BASE exit 0, same ids per row, both runs)
RI-017: OPEN, not touched (no shared log edited by hand; log line by `--log`, commit by commit_step.py)
GUARDED entries that touch this item:
RI-002: GUARDED, held (no value defaulted; missing outer env is the wrapper's case)
RI-006: GUARDED, held (no typed totals; counts from collect-only, runner and pytest lines)
RI-007: GUARDED, held (code committed together with 05 in 1e7e209; mutants only at that sha)
RI-008: GUARDED, held (py_compile on 3.11)
RI-009: GUARDED, held (own mkdtemp dir; no git stash; no other item's file touched)
RI-012: GUARDED, held (whole-value asserts: `== (0, "")`, `== "True"`/`"False"`, fullmatch)
RI-015: GUARDED, held; near miss closed by this item: the build worktree full suite leaves no scripts/__pycache__ (T6), the parent leaves `scripts/__pycache__/check_pipeline.cpython-313.pyc`
RI-003, RI-004, RI-005, RI-010, RI-011, RI-013: checked, not touched.
