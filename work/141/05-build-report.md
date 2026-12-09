# 05 Build report - 141
Scratch dir: /tmp/scratch/i2-141-r1-6hgrcqk8
## Changes made (file: what changed)
- scripts/mutants.py: the probe_guardrails load (old L59-63) is now 04 Files 1 word for word: `_PG_PATH`, `spec_from_file_location`, `module_from_spec`, `exec(compile(_PG_PATH.read_bytes(), str(_PG_PATH), "exec", dont_inherit=True), _pg.__dict__)`, then the unchanged `junit_key, read_junit, JunitError = ...` line. The docstring paragraph "The repo's working files are never opened for writing ..." gets the last sentence "probe_guardrails.py is loaded with the builtin compile, so the runner reads and writes no `.pyc` of it (item 141)." No other line changed.
- tests/conftest.py: `import os`; new `child_env(**extra)` returning `{**os.environ, **extra, "PYTHONDONTWRITEBYTECODE": "1"}` (guard set last, C5), placed above the 137 comment block; 03 step 5's two sentences appended word for word to the comment above `no_child_bytecode` (the comment still sits directly above that fixture).
- tests/test_stale_bytecode.py: imports `ast`, `itertools`, `shutil`, `pytest`, `child_env`; constants ENV_SPAWNS, ALWAYS_SPAWNS, PY_FLAGS, ISOLATE and the five helpers `_fixture_scope`, `_child_env_call`, `_isolating`, `_spawn_problem`, `_wider_spawns`, each exactly as 04 Files 2 (copied byte for byte; the lister keys below match 04's predicted keys one for one). Small test helpers `_run`, `_copy_scripts`, `_import_mutants`, constants THREE and OLD_LOAD, `_case`, SYNTH. Tests T1 `test_mutants_help_writes_no_pyc[plain, isolated]`, T2 `test_mutants_import_writes_no_pg_pyc`, T3 `test_mutants_never_reads_stale_pg_pyc`, T4 `test_isolated_cli_guard[current, oldest]`, T5 `test_py_compile_ignores_B`, T6 `test_child_env_helper`, T7 `test_fixture_scope_table[d1..d15]`, T8 `test_wider_spawn_check_flags_synthetic[s1..s19]`, T9 `test_spawn_tables`, T10 `test_wider_fixtures_use_child_env`.
- tests/test_pipeline_check.py: constant `I_FLAG_RULE` after `test_bytecode_sentence_same_in_four_files` (03 Decision 2's sentence, extracted from 03 L74 by script and checked equal after `exec` of the constant), and T11 `test_i_flag_rule_in_three_agents` (both substrings; count 1 and `BYTECODE + " " + I_FLAG_RULE` in each of i2/i3/a1; count 0 in run-item.md).
- .claude/agents/i2-builder.md, i3-verifier.md, a1-auditor.md: `" " + I_FLAG_RULE` inserted right after the BYTECODE sentence's "(item 107).", same line. No other text change. run-item.md unchanged.

Deviation-free except one ordering choice inside T1 (see Deviations).

## Connectivity check
- [x] every new function/rule is used: `_fixture_scope` and `_spawn_problem` are called by `_wider_spawns`; `_child_env_call` by `_spawn_problem`; `_isolating` by `_spawn_problem`; `_wider_spawns` by T8 and T10; `child_env` by T6 and is the one env= value T10 accepts; the four tables by the helpers and pinned whole in T9; `I_FLAG_RULE` by T11 and present in the three agent files; `_PG_PATH` in the mutants.py load; `_run`, `_copy_scripts`, `_import_mutants`, THREE, OLD_LOAD, `_case`, SYNTH each used by the tests above.
- [x] every input has a source, every output has a consumer: inputs are the copied scripts (T1-T3), the interpreters (T4: sys.executable and python3.10/3.11 from PATH), the tests/ tree (T10) and synthetic sources (T7, T8); outputs are pytest pass/fail, the T10 printed list (pasted below), and the agent text read by I2/I3/A1.
- [x] every branch ends in a defined result: `_fixture_scope` returns None / "function" / "wider" on every path (positional args, `**`, non-literal and non-"function" scopes all "wider", fail closed); `_spawn_problem` returns one of three reasons or None; ALWAYS_SPAWNS names are flagged whatever their env=; oldest python absent -> pytest SKIP "neither python3.10 nor python3.11 on PATH" (never a pass); probe_guardrails.py missing from a copy -> `--help` exits non-zero, so T1 fails.
- [x] no leftover TODOs or unused files: `git diff -U0 HEAD -- scripts/mutants.py tests/conftest.py tests/test_stale_bytecode.py tests/test_pipeline_check.py | grep -nE "^\+.*(fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)|: (float|int) = [0-9]|TODO|FIXME)"` printed nothing (`grep exit 1`).
- Missing-data grep (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/ config/` printed nothing, so 0 new or changed hits. No dataclass field added. `git diff -U0 HEAD | grep -nE "^\+.*[^-=!<>]\s(<|>)\s"` printed nothing (`cmp grep exit 1`): no new `<`/`>` test that could pass on NaN; the build compares strings, AST nodes and ints only.
- Missing inputs (04 Rule trace): oldest python -> T4[oldest] skip text (it ran here, python3.11); missing probe file -> T1 fails; unknown scope (`**`, non-literal, positional, non-"function" literal) -> d6, d7, d8, d11, s3, s14, s15 read as wider; env absent / `**kw` / not child_env -> s1, s19, s9, s11, s12 flagged; bare-name spawn -> s8 flagged; outer env -> every T1-T5 child uses `_env()`. None is read as a pass.

Limit (03 Decision 4, copied): a text pin proves the sentence exists, not that a manual command obeyed it. The static check sees direct spawns in a fixture body only, not fixture -> helper -> subprocess.

## Test output (pasted, not summarized)
Environment (RI-015, item 107). Every python3/pytest/conjuncts/mutants command below carried both variables; the pyc dir was made by the mkdtemp command inside the scratch dir before any repo command ran:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-bwf_x2pj python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-141-r1-6hgrcqk8/pyc-bwf_x2pj
```
No `-I`/`-E` command was run by me outside the tests (the tests' own children run under `_env()` with their own prefixes).

Run 1 (red, before the mutants.py change; tests, conftest and agent edits in place, mutants.py at HEAD b9367d8). Command `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-bwf_x2pj python3 -m pytest -q -p no:cacheprovider -rs tests/test_stale_bytecode.py`, output filtered by `grep -E "^(E  |FAILED|SKIPPED|[0-9]+ (failed|passed))|Error|^tests/"`:
```
E       AssertionError: assert [PosixPath('/...hon-313.pyc')] == []
E         
E         Left contains one more item: PosixPath('/tmp/pytest-of-root/pytest-533/test_mutants_help_writes_no_py0/a/scripts/__pycache__/probe_guardrails.cpython-313.pyc')
E         Use -v to get more diff
tests/test_stale_bytecode.py:224: AssertionError
E       AssertionError: assert [PosixPath('/...hon-313.pyc')] == []
E         
E         Left contains one more item: PosixPath('/tmp/pytest-of-root/pytest-533/test_mutants_help_writes_no_py1/a/scripts/__pycache__/probe_guardrails.cpython-313.pyc')
E         Use -v to get more diff
tests/test_stale_bytecode.py:224: AssertionError
E       AssertionError: assert ['mutants', '...e_guardrails'] == ['mutants']
E         
E         Left contains one more item: 'probe_guardrails'
E         Use -v to get more diff
tests/test_stale_bytecode.py:235: AssertionError
E       AssertionError: assert '1' == '0'
E         
E         - 0
E         + 1
tests/test_stale_bytecode.py:256: AssertionError
4 failed, 44 passed in 4.44s
```
T1[plain] and T1[isolated] each fail at L224 (the main leg: 1 pyc, `probe_guardrails.cpython-313.pyc`); their control leg (L218-219, the old `exec_module` load in `b/`, exactly 1 pyc) ran first and passed. T2 fails with `['mutants', 'probe_guardrails']`; T3 prints `1` (the stale pyc was read). Every other new test passed, T4[oldest] included (no SKIPPED line).

Run 2 (after the mutants.py change, 04 Runs 2 selection):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-bwf_x2pj python3 -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_pipeline_check.py -k "stale or child_env or i_flag or bytecode or env_fact"
....................................................                     [100%]
52 passed, 845 deselected in 4.01s
```
T10 list and T4 params (`-rA`, filtered by `grep -E "wider fixtures|PASSED|SKIPPED|FAILED|passed"`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-bwf_x2pj python3 -m pytest -q -p no:cacheprovider -rA tests/test_stale_bytecode.py -k "wider_fixtures_use_child_env or isolated_cli_guard"
wider fixtures: ['tests/conftest.py::runs', 'tests/conftest.py::synth_a', 'tests/test_realtest.py::bac', 'tests/test_realtest.py::data_root', 'tests/test_report.py::infeasible_csv', 'tests/test_report.py::quick']
PASSED tests/test_stale_bytecode.py::test_isolated_cli_guard[current]
PASSED tests/test_stale_bytecode.py::test_isolated_cli_guard[oldest]
PASSED tests/test_stale_bytecode.py::test_wider_fixtures_use_child_env
3 passed, 45 deselected in 0.45s
```
Interpreters: current is /usr/local/bin/python3 (3.13.18); oldest is /usr/bin/python3.11 (`which python3.10` printed nothing). T4[oldest] RAN and passed: legs (a)-(d), (h) `-IB` -> `1 1` and (i) `-Ec` -> `1` hold on 3.11, so C1 and I_FLAG_RULE hold there; no stop gate fires. Feasibility (RI-001): 6 wider fixtures of the tests/ tree, 0 flagged, measured by the AST walk itself (list above), equal to 03's 6 of 12.

Build part written before the build commit; the full suite, Done line, compound checks and mutants follow the build commit (items 053/124).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat HEAD` lists .claude/agents/a1-auditor.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md, scripts/mutants.py, tests/conftest.py, tests/test_pipeline_check.py, tests/test_stale_bytecode.py; nothing under ccbot/, config/ or data/real/)

## Deviations from plan
1. T1 order: the control leg (old `exec_module` load in `tmp_path/"b"`) runs before the main leg, not after. Reason: 04 Runs 1 asks that the red run show the control leg passing; with the control last, the red run stops at the main leg's assert and the control never runs. Same asserts, same dirs (b is outside a's rglob root), no change to what T1 checks.

File count (item 123), this round, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M .claude/agents/a1-auditor.md
 M .claude/agents/i2-builder.md
 M .claude/agents/i3-verifier.md
 M scripts/mutants.py
 M tests/conftest.py
 M tests/test_pipeline_check.py
 M tests/test_stale_bytecode.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
7
```
Every listed path is this round's own edit; 7 equals 04's "7 files planned".
