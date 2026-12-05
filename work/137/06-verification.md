# 06 Verification - 137
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i3-verifier.md` and `.claude/commands/run-item.md` read in this checkout. `<scratch>` = the Scratch dir above. All runs were made in my own detached worktrees inside it (`git worktree add --detach`): `<scratch>/head-env` and `<scratch>/head-unset` at df2bab4 (build 1e7e209 + full 05 + I2 log line; `git diff --stat 1e7e209 df2bab4 -- tests scripts ccbot config` printed nothing), `<scratch>/parent-env` and `<scratch>/parent-unset` at the build's parent 9ba1fad, `<scratch>/mut` at df2bab4 (mutants.py, T1, T3, py_compile). Pyc dirs, each made by the same mkdtemp command with prefix `pyc-` inside `<scratch>`: `pyc-qb2ndir8` (head-env suite and its check_pipeline run), `pyc-oryg38k8` (parent-env suite), `pyc-xhrjqq_2` (both mutant runs, T1, T3 guarded run, test_safety). Each worktree had 0 `.pyc` files and empty `git status --short --ignored` right after `git worktree add`. Nothing was run in the main checkout except check_handoff.py, check_pipeline.py and the commit.

## I1 audit (plan vs research)
- 04 Files 1-3 carry 03 map steps 1-5 one to one (Rule trace table, 18 rows; I checked each against 03 rows 1-7 of the map and fact-check rows 9-60). Case a/b fixture, docstring, `loop` in the name, no step files, FIELDS only: as 03 step 1. Conftest fixture: function-scoped autouse `monkeypatch.setenv`, comment with 03's 4 clauses: as 03 step 3. Target + wrapper: as 03 step 4.
- Changes beyond 03 are listed under "Why with changes" and each is sourced: (1) `-E` call added: 03 Self-check left "-I or -E" to I1, and 03 row 44 (docs: `-E` ignores PYTHON* variables) is the source; (2) wrapper env from test_stale_bytecode's existing `_env()` (file read, L19-23) plus PYTEST_PLUGINS pop (03 step 4 lists it) and a fresh PYTHONPYCACHEPREFIX, sourced by extra research 1 (pytest rewrite.py, docs.python.org sys page, 03 F19); (3) M-b4 row and the corrected M-b2 expectation are derived by trace from 03 row 41 (outer env masks a dropped fixture); (4) anchor rule for the comment follows from mutants.py's one-occurrence rule. Last-line `fullmatch` instead of 03's `startswith` is a stricter RI-012 form, stated in the Rule trace. No unsourced addition.
- Extra research 2 (spawn census, 16 grep lines = 11 unguarded + 5 others, plus test_safety L127) re-derives 03 row 31 rather than copying it (RI-006); I re-ran the grep (`grep -rn "sys\.executable" tests/*.py`) at df2bab4: the 11 unguarded sites and L6998/L7076 `-B` are as listed; the build adds 2 more (the new `_child_flag` and wrapper calls in test_stale_bytecode.py), both covered by the new tests themselves.
- No rule the person follows (001) changes: test-only (tests/ only), no ccbot/, config/, broker or screen path. No rule-text update or request needed.
- check_handoff (03 exists), run by me from the repo root:
```
$ python3 scripts/check_handoff.py 137; echo "exit $?"
sources count (unique URLs in 01-research.md): 4
fact-check rows: 52
totals line: 52 rows -> 41 as-is, 11 fixed, 0 removed
PASS
exit 0
```

## I2 audit (build vs plan)
`git diff 9ba1fad 1e7e209 -- tests/` read line by line against 04:
- tests/test_pipeline_check.py: `test_loop_log_counts_own_agent_only` placed right after `test_loop_log_i3_covered_by_round_line`; docstring word for word from 04 Files 1; case a `_loop_log_item(tmp_path / "a", 3)` + 2 × `_log_line(..., "I3", FIELDS["I3"])`, `_log(...) == (0, "")`, `_written(...)`; case b mirror with `agent="I3"` and 2 I2 lines. Not parametrized, no step files. Matches.
- tests/conftest.py: 4-line comment word for word from 04 Files 2, then `@pytest.fixture(autouse=True)` / `def no_child_bytecode(monkeypatch):` / `monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")`, after `no_network`. Each mutant anchor occurs once in the file (count printed below). Matches.
- tests/test_stale_bytecode.py: docstring line (wrapped to 2 lines, text unchanged; 05 Deviation note 2), `import re`, `from conftest import REPO`, helper `_child_flag` (05 Deviation note 1: same argv, env, options as 04's four calls), `test_children_get_no_bytecode_env` with the 4 whole-value asserts of 04 (None/copy -> "True", `-I`/`-E` -> "False"), `test_conftest_sets_no_bytecode_without_outer_env` with `_env(PYTHONPYCACHEPREFIX=...)`, PYTEST_PLUGINS popped, prefix dir made, the exact argv, cwd, timeout of 04, `returncode == 0` and fullmatch `1 passed in [0-9.]+s` on the last non-empty line. Matches.
- File count: `git diff --stat 9ba1fad 1e7e209` lists the 3 planned test files + work/137/05; 3 planned, 3 built.
- Connectivity re-done: the fixture is autouse (M-b4 shows the wrapper depends on that); `_child_flag` has 4 callers; `REPO` and `re` used by the wrapper; all 3 new ids collected (suite 1563 -> 1566 in my parent and head runs below; T2 BASE 40 ids, T4 BASE 26 ids). The wrapper fails rather than passing on empty stdout (`[-1]` on an empty list raises IndexError).
- 05 grep reasons re-checked at df2bab4: missing-data grep on ccbot/ -> `38` (same as 05), `git diff --stat 9ba1fad 1e7e209 -- ccbot/ config/ data/ scripts/` printed nothing; `git diff -U0 9ba1fad 1e7e209 -- tests/ | grep '^+' | awk 'length > 121' | wc -l` -> `0`; `grep -c TODO` on the two smaller files -> 0 and 0, and 0 `TODO` in the diff of tests/.
- RI-012 (item 059): the build adds no code that classifies an error or reply by text; the only text match is a test assert, a `re.fullmatch` on the whole summary line. No negative test needed.
- Item 062 (simulator/replay): not applicable (no simulator or replay).
- Data-hole checks: not applicable (no data window).

## Tests re-run (output)
Env line (item 107), for the pyc dir used by both mutant runs:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-xhrjqq_2 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/pyc-xhrjqq_2
```
Rows files `<scratch>/rows-t2.json` and `<scratch>/rows-t4.json` are my own (not 05's). Anchor counts in `<scratch>/mut` before the runs (`str.count` of each anchor in its file): x-log-count-all-agents 1, x-half-i3 1, x-half-i2 1, M-b1 1, M-b2 1, M-b3 1, M-b4 1, M-b5-delenv 1. M-b5-delenv is my extra row (fixture deletes the variable instead of setting it).

T2 (04 T2, Done line a), at df2bab4 (holds build and 05):
```
$ cd <scratch>/mut   # df2bab4
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-xhrjqq_2 python3 scripts/mutants.py --ref df2bab4 --rows <scratch>/rows-t2.json --paths tests/test_pipeline_check.py -k "loop or round_unreadable_log_refused or untimed_refused_from_090" --scratch <scratch>/runs; echo "exit $?"
REF df2bab4 = df2bab4d4fef6d8eec8e7d568271ac19b5faaab2
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == df2bab4d4fef:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == df2bab4d4fef:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == df2bab4d4fef:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 b4218600d1a55520be6b415e060c637f48c4f765b7e10e23d19bb661b77d4a45 == df2bab4d4fef:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k loop or round_unreadable_log_refused or untimed_refused_from_090
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp_k4vepeu/pyc-base-gg9r2_p4
BASE exit 0 | 40 ids | df2bab4d4fef | 40 passed, 0 skipped
x-log-count-all-agents KILLED | 1 failed of 40 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp_k4vepeu/pyc-0-w07zywrh
    FAILED tests.test_pipeline_check::test_loop_log_counts_own_agent_only
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
x-half-i3 KILLED | 1 failed of 40 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp_k4vepeu/pyc-1-3ze_5nlt
    FAILED tests.test_pipeline_check::test_loop_log_counts_own_agent_only
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
x-half-i2 KILLED | 1 failed of 40 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp_k4vepeu/pyc-2-ng6pqh2r
    FAILED tests.test_pipeline_check::test_loop_log_counts_own_agent_only
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 3
exit 0
```

Mutant base: 40 ids at df2bab4d4fef
Mutant rows: 3

| Runner id | Edit (scripts/check_pipeline.py, `if r[1] == agent) + 1`) | Expected (04) | Measured | Result |
|---|---|---|---|---|
| x-log-count-all-agents | -> `) + 1` | test_loop_log_counts_own_agent_only | 1 of 40: test_loop_log_counts_own_agent_only | KILLED |
| x-half-i3 | -> `if r[1] in ("I3", agent)) + 1` | test_loop_log_counts_own_agent_only (case b) | 1 of 40: test_loop_log_counts_own_agent_only | KILLED |
| x-half-i2 | -> `if r[1] in ("I2", agent)) + 1` | test_loop_log_counts_own_agent_only (case a) | 1 of 40: test_loop_log_counts_own_agent_only | KILLED |

Same result as 05, whose runner line reads BASE exit 0 | 40 ids | 1e7e20906c44 and ROWS 3 with the same killers. Done line (a) holds: `x-log-count-all-agents` is killed inside 130's own `-k` set. N = 39 on the parent was measured by 05 (collect-only at 9ba1fad); my parent suite below has 1563 passed vs 1566 at head, consistent with N + 1 for this selection.

T4 (04 T4), same worktree and pyc dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-xhrjqq_2 python3 scripts/mutants.py --ref df2bab4 --rows <scratch>/rows-t4.json --paths tests/test_stale_bytecode.py tests/test_probe_guardrails.py --scratch <scratch>/runs; echo "exit $?"
REF df2bab4 = df2bab4d4fef6d8eec8e7d568271ac19b5faaab2
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == df2bab4d4fef:pyproject.toml
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == df2bab4d4fef:tests/conftest.py
FILE tests/test_probe_guardrails.py sha256 9ad71373f9adb740996d7754a1d432e8c836a42ac95584a1e324ebf346b3ab82 == df2bab4d4fef:tests/test_probe_guardrails.py
FILE tests/test_stale_bytecode.py sha256 0f4aae23186643b47d001885c21924586d516c5f07623bf457fc30ece8e8d61b == df2bab4d4fef:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py tests/test_probe_guardrails.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp32p8d_pk/pyc-base-r0sxu4ep
BASE exit 0 | 26 ids | df2bab4d4fef | 26 passed, 0 skipped
M-b1 KILLED | 1 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp32p8d_pk/pyc-0-bbuypj1n
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b2 KILLED | 2 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp32p8d_pk/pyc-1-p7brnuvg
    FAILED tests.test_stale_bytecode::test_children_get_no_bytecode_env
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b3 KILLED | 1 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp32p8d_pk/pyc-2-awx8syy3
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b4 KILLED | 1 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp32p8d_pk/pyc-3-vagsb1ec
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
M-b5-delenv KILLED | 2 failed of 26 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/runs/tmp32p8d_pk/pyc-4-idsiyd9r
    FAILED tests.test_stale_bytecode::test_children_get_no_bytecode_env
    FAILED tests.test_stale_bytecode::test_conftest_sets_no_bytecode_without_outer_env
RESTORED tests/conftest.py sha256 e6ac8879aca2
ROWS 5
exit 0
```

Mutant base: 26 ids at df2bab4d4fef
Mutant rows: 5

| Runner id | Edit (tests/conftest.py) | Expected (04) | Measured | Result |
|---|---|---|---|---|
| M-b1 | `monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")` -> `pass` | wrapper only | 1 of 26: test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b2 | value `"1"` -> `""` | target + wrapper | 2 of 26: test_children_get_no_bytecode_env, test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b3 | name -> `PYTHONDONTWRITEBYTECODE_X` | wrapper only | 1 of 26: test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b4 | `@pytest.fixture(autouse=True)` -> `@pytest.fixture` | wrapper only | 1 of 26: test_conftest_sets_no_bytecode_without_outer_env | KILLED |
| M-b5-delenv (I3 extra) | `monkeypatch.setenv(...)` -> `monkeypatch.delenv("PYTHONDONTWRITEBYTECODE", raising=False)` | target + wrapper (trace: removes the runner's outer 1) | 2 of 26: test_children_get_no_bytecode_env, test_conftest_sets_no_bytecode_without_outer_env | KILLED |

M-b1 to M-b4 equal 04 Expected result 4 and 05's table (05's runner line reads ROWS 4).

T1 and T3 (04), in `<scratch>/mut` at df2bab4:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-xhrjqq_2 python3 -B -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py::test_loop_log_counts_own_agent_only
1 passed in 3.66s
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-xhrjqq_2 python3 -B -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_probe_guardrails.py
26 passed in 37.16s
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_probe_guardrails.py
26 passed in 16.01s
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-xhrjqq_2 python3 -B -m pytest -q -p no:cacheprovider -rs tests/test_safety.py
9 passed in 3.78s
$ git status --short --ignored; echo "git exit $?"
git exit 0
```
(The `env -u` run was the last command on pyc-xhrjqq_2's worktree; no later run used that pyc dir.) `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran (not skipped): `which python3.10 python3.11` printed only `/usr/bin/python3.11`. `python3 --version` -> `Python 3.13.18`. py_compile (RI-008), to a scratch cfile so nothing lands in tests/:
```
$ for f in tests/conftest.py tests/test_pipeline_check.py tests/test_stale_bytecode.py; do PYTHONDONTWRITEBYTECODE=1 python3.11 -c "import py_compile,sys; py_compile.compile(sys.argv[1], cfile='<scratch>/x.pyc', doraise=True); print('ok', sys.argv[1])" $f; done
ok tests/conftest.py
ok tests/test_pipeline_check.py
ok tests/test_stale_bytecode.py
```

T6 / Done line (b), four full suites in fresh worktrees (each had 0 `.pyc` and empty `git status --short --ignored` before the run). Two env forms: "env" = PYTHONDONTWRITEBYTECODE=1 + fresh prefix on the parent (the form 131's I3 used), "unset" = `env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX` (04 T6). `-B` and `-p no:cacheprovider` on the parent in all four. The env and unset pairs ran at the same time (load), so seconds are not a cost measure.
```
$ cd <scratch>/head-env   # df2bab4
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-qb2ndir8 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/pyc-qb2ndir8
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-qb2ndir8 python3 -B -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1566 passed, 1 skipped in 463.28s (0:07:43)
pytest exit 1
$ git status --short --ignored; echo "git exit $?"
git exit 0
$ find . -name "*.pyc" -not -path "./.git/*"
(no output)

$ cd <scratch>/parent-env   # 9ba1fad
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-oryg38k8 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-137-r1-rlrywzeq/pyc-oryg38k8
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-oryg38k8 python3 -B -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1563 passed, 1 skipped in 459.28s (0:07:39)
pytest exit 1
$ git status --short --ignored; echo "git exit $?"
git exit 0
$ find . -name "*.pyc" -not -path "./.git/*"
(no output)

$ cd <scratch>/head-unset   # df2bab4
$ rm -rf scripts/__pycache__; git status --short --ignored scripts/; echo "pre git exit $?"
pre git exit 0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
False None
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1566 passed, 1 skipped in 262.27s (0:04:22)
pytest exit 1
$ git status --short --ignored scripts/; echo "git exit $?"
git exit 0
$ git status --short --ignored; echo "git exit $?"
git exit 0
$ find . -name "*.pyc" -not -path "./.git/*"
(no output)

$ cd <scratch>/parent-unset   # 9ba1fad
$ find . -name "*.pyc" -not -path "./.git/*" | wc -l
0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 -B -m pytest -q -p no:cacheprovider
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1563 passed, 1 skipped in 266.81s (0:04:26)
pytest exit 1
$ git status --short --ignored; echo "git exit $?"
!! scripts/__pycache__/
git exit 0
$ find . -name "*.pyc" -not -path "./.git/*" -printf "%p %TT\n"
./scripts/__pycache__/check_pipeline.cpython-313.pyc 01:04:31.7467104010
```
Done line (b) holds: the parent writes `scripts/__pycache__/check_pipeline.cpython-313.pyc` when the outer variable is absent (writer reproduced, as in 05); the head writes no `.pyc` anywhere in the worktree in either env form. Pass counts: 1566 head = 1563 parent + 3 (04 Expected result 6), in both forms.

probe_guardrails question (131's 06 observation, asked by the orchestrator): `scripts/__pycache__/probe_guardrails.cpython-313.pyc` was not reproduced in any of my four fresh-worktree suites, at the parent 9ba1fad or at the head, in either env form (finds above; only check_pipeline's pyc, only at parent-unset). So 137's build is not shown to cover it, because there is nothing at 9ba1fad to cover: no suite run writes it. Code reading supports this: the only loaders of scripts/probe_guardrails.py in the suite are in-process (`spec_from_file_location` in tests/test_probe_guardrails.py L17-19, and scripts/mutants.py L39-40, which tests/test_mutants.py L19 loads in process); `grep` of tests/*.py finds no subprocess that runs mutants.py or probe_guardrails.py on the repo's own files (test_mutants.py L563 is an assert on `cmd`). An in-process load follows the parent's `-B`, so the suite cannot write it. A process outside pytest that imports mutants.py (e.g. `python3 scripts/mutants.py ...` run in that worktree without PYTHONDONTWRITEBYTECODE) would write it, and no conftest fixture can reach such a process. Also, with PYTHONPYCACHEPREFIX set, any write would go under the prefix, not into scripts/__pycache__; so an in-tree file under 131's stated env must come from a process without that env. Cause not established; follow-up 1 below.

Failing test in all four suites: `test_repo_pipeline_has_no_skipped_items`, pre-existing. `python3 scripts/check_pipeline.py` in `<scratch>/head-env` (env guards set) printed `I3 FAIL: 122`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, `UNTRACKED CHANGE: ab4effa ...`, `INCOMPLETE: none`, `SKIPPED: none`, `STASH: none`, `RULES BRANCH: none`, exit 1: the same pre-existing entries 05 reports for the parent; 137 shows `in progress (FULL: next 06)` there, and no INCOMPLETE line.

Conjuncts (item 125): 04 has no Compound checks target ("Compound checks: none. No function in scripts/ or ccbot/ changes"), so no conjuncts.py run is required.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 9ba1fad 1e7e209`: tests/conftest.py, tests/test_pipeline_check.py, tests/test_stale_bytecode.py, work/137/05-build-report.md; no TRIGGER file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017, RI-002, RI-006, RI-007, RI-008, RI-012, RI-015 (open or ESCALATED: RI-001, RI-014, RI-016, RI-017; plus GUARDED entries this item touches)
- RI-001 (ESCALATED): both counted rules re-run, not copied: loop rule 2 of 2 cases (T1 pass; T2 3 of 3 rows killed by the new test); spawn census re-grepped at df2bab4 (11 unguarded sites as 04 says). Numbers cited in 04/05 (BASE 40 and 26 ids, N 39 on the parent from 05) match my runner lines and my 1563/1566 pass counts.
- RI-014 (OPEN): nothing depends on clone depth; all my runs in fresh `git worktree add --detach` worktrees of the full clone.
- RI-016 (OPEN): both runner runs at df2bab4 (build + 05): sha256 vs commit, CLEAN 0 lines, BASE exit 0, same ids per row, kills are ids that passed in BASE.
- RI-017 (OPEN): this file has no HTML comment (I left the template comments out), so none is left open; no shared log edited by hand (log line by `--log`, commit by commit_step.py).
- RI-002 (GUARDED): no value defaulted; not a BUG item, so no removed default to restore.
- RI-006 (GUARDED): `Mutant base:`/`Mutant rows:` copied from my fenced BASE and ROWS lines; pass counts copied from pytest lines.
- RI-007 (GUARDED): code and 05 draft committed together (1e7e209); mutants run at df2bab4, which holds both.
- RI-008 (GUARDED): python3.11 compile of the 3 files and test_safety's compile test both ran (python3.10 absent).
- RI-012 (GUARDED): no text-classifying code added; whole-value asserts and a fullmatch.
- RI-015 (GUARDED, near miss this item closes): every mutant/probe run with PYTHONDONTWRITEBYTECODE=1 and a fresh prefix (env lines above); Done line (b) measured in fresh worktrees: no pyc at head in either form. The probe_guardrails pyc from 131's note is not reproduced (follow-up 1).

## Pipeline line (step 2)
check_pipeline line: `137: awaiting A1 (FULL)`

## Sent back / sent to Audit
Sent to Audit (07-audit-task.md). No send-back. Follow-ups (not 137's closure):
1. 131's 06 saw `scripts/__pycache__/probe_guardrails.cpython-313.pyc` after a guarded full suite at 8960376. In my fresh worktrees no suite run, guarded or unguarded, at 9ba1fad or df2bab4, writes it, and the suite only loads probe_guardrails.py in process. Most likely source: a command run in that worktree outside pytest without the variable (e.g. `python3 scripts/mutants.py` or another importer of mutants.py). If it is seen again, record the command history of that worktree; it is outside what a conftest fixture can guard.
2. Known limit (04/05): a future session- or module-scoped fixture that starts a child Python runs outside the function-scoped `no_child_bytecode`.
