# 05 Build report - 141
Scratch dir: /tmp/scratch/i2-141-r1-6hgrcqk8
Scratch dir: /tmp/scratch/i2-141-r2-nqml85h7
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

Full suite (04 Runs 2), from the repo root at the build commit 37af812 (the checkout held no other change; 07:05:34 to 07:10:55 UTC), run alone. Command `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-bwf_x2pj python3 -m pytest -q`; tail of the output:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1794 passed, 1 skipped in 319.18s (0:05:19)
```
Round 1's `Suite:` line (moved into this fence in round 2, item 082):
```
Suite: 1 failed, 1794 passed, 1 skipped in 319.18s (0:05:19)
```

The one failure is `test_repo_pipeline_has_no_skipped_items`. Its check_pipeline listing (grep of the `E` lines) shows `I3 FAIL: 122`, `A1 FAIL: none`, `LOOP LIMIT: 122 (round 4: I2, I3; no ... line in request.md for round(s) 4; item 130)`, `INCOMPLETE: 141 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))`, `UNTRACKED CHANGE: none`, `SKIPPED: none`. The 122 lines are the known person-parked failure (item 071, RI-018: expected, not a defect of this build); the 141 line is this item's own in-progress state at the build commit (this part of 05 adds both markers; the I2 log line follows). tests/test_mutants.py (which loads mutants.py in process) and tests/test_safety.py pass.

Python 3.10/3.11 (04 Runs 3): `which python3.10` printed nothing; `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran on /usr/bin/python3.11 and passed (`PASSED tests/test_safety.py::test_every_py_compiles_on_oldest_python`, `1 passed, 8 deselected in 0.23s`, with the second pyc dir below). T4[oldest] ran on python3.11 and passed (Run 2 above). No `py_compile` was run.

Done line (04 Runs 4, 03 step 8), a fresh scratch worktree `/tmp/scratch/i2-141-r1-6hgrcqk8/done-wt` of 37af812 (`git worktree add --detach`, removed after):
```
37af812 Item 141: I2 build (mutants.py compile load, child_env, wider-fixture check, I_FLAG_RULE) + 05 build part
$ find scripts -name '*.pyc' | wc -l
0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 scripts/mutants.py --help >/dev/null; echo "exit $?"
exit 0
$ find scripts -name '*.pyc' | wc -l
0
```
0 after an unguarded `--help` (137 A1 measured 1 before the fix). That `--help` ran without the guard on purpose, so every later command uses a new pyc dir made by the same mkdtemp command (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx
```

Compound checks (04 Guardrail tests), lister output at the build commit (`git diff --quiet 37af812 -- tests/test_stale_bytecode.py tests/conftest.py` exit 0). The key lists equal 04's predicted keys one for one (CONJUNCTS 12, 5, 7, 10, 4, as predicted), so there is no unpredicted key and no Deviation. `child_env` prints `ERROR empty window` (exit 2), as 04 expected; hand rows M10 and M11 stand in for it.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _fixture_scope; echo "exit $?"
_fixture_scope/test@+2.1:negate isinstance(dec, ast.Call)
_fixture_scope/test@+3.1:negate call
_fixture_scope/test@+4.1:negate isinstance(f, ast.Attribute)
_fixture_scope/cmp@+5.1:eq name != "fixture"
_fixture_scope/cmp@+7.1:is-not call is None
_fixture_scope/test@+9.1:negate call.args
_fixture_scope/cmp@+12.1:is-not kw.arg is None
_fixture_scope/cmp@+14.1:ne kw.arg == "scope"
_fixture_scope/and@+15.1:swap isinstance(kw.value, ast.Constant) and kw.value.value == "function"
_fixture_scope/opnd@+15.1:drop isinstance(kw.value, ast.Constant)
_fixture_scope/opnd@+15.2:drop kw.value.value == "function"
_fixture_scope/cmp@+15.1:ne kw.value.value == "function"
NOT LISTED other-call 4
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _child_env_call; echo "exit $?"
_child_env_call/and@+2.1:swap isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "child_env"
_child_env_call/opnd@+2.1:drop isinstance(node, ast.Call)
_child_env_call/opnd@+2.2:drop isinstance(node.func, ast.Name)
_child_env_call/opnd@+2.3:drop node.func.id == "child_env"
_child_env_call/cmp@+2.1:ne node.func.id == "child_env"
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _isolating; echo "exit $?"
_isolating/and@+2.1:swap isinstance(node, ast.Constant) and isinstance(node.value, str)
_isolating/opnd@+2.1:drop isinstance(node, ast.Constant)
_isolating/opnd@+2.2:drop isinstance(node.value, str)
_isolating/and@+3.1:swap s[:1] == "-" and bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
_isolating/opnd@+3.1:drop s[:1] == "-"
_isolating/cmp@+3.1:ne s[:1] == "-"
_isolating/opnd@+3.2:drop bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
NOT LISTED other-call 5
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 7
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_problem; echo "exit $?"
_spawn_problem/test@+3.1:negate isinstance(f, ast.Attribute)
_spawn_problem/cmp@+4.1:not-in name in ALWAYS_SPAWNS
_spawn_problem/cmp@+6.1:in name not in ENV_SPAWNS
_spawn_problem/cmp@+8.1:ne kw.arg == "env"
_spawn_problem/or@+9.1:swap not env or not _child_env_call(env[0])
_spawn_problem/opnd@+9.1:drop not env
_spawn_problem/not@+9.1:drop not env
_spawn_problem/opnd@+9.2:drop not _child_env_call(env[0])
_spawn_problem/not@+9.2:drop not _child_env_call(env[0])
_spawn_problem/test@+11.1:negate any(_isolating(n) for a in call.args for n in ast.walk(a))
NOT LISTED other-call 6
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 10
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _wider_spawns; echo "exit $?"
_wider_spawns/not@+4.1:drop not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
_wider_spawns/cmp@+6.1:in "wider" not in [_fixture_scope(d) for d in node.decorator_list]
_wider_spawns/test@+10.1:negate isinstance(sub, ast.Call)
_wider_spawns/test@+11.1:negate why
NOT LISTED other-call 9
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/conftest.py child_env; echo "exit $?"
ERROR empty window: lines 23-25 in child_env
exit 2
```

NOT LISTED kinds with n > 0 (items 114, 125), each with hand rows or a reason (04's, checked against the code as built):
- `_fixture_scope` other-call 4: hand row M8b (`getattr(f, "id", None)` -> `None`), KILLED by d2 (below). The 3 isinstance calls: none: each is the test or an operand of a keyed node above (test@+2.1, test@+4.1, opnd@+15.1), whose key mutant already removes it.
- `_child_env_call` other-call 2: none: both isinstance calls are operands with their own drop keys (opnd@+2.1, opnd@+2.2).
- `_isolating` other-call 5, subscript 2, binop 1, int-constant 2: hand rows hs1, hs2 (subscripts), hi1, hi2 (int constants), hb1 (binop), ht1 (takewhile call), all KILLED (below). Other calls: none: isinstance has drop keys (opnd@+2.1, opnd@+2.2); bool's operand is dropped by opnd@+3.2; set -> frozenset gives the same truth value for every input.
- `_spawn_problem` other-call 6, subscript 1, int-constant 1: hand rows M8 (getattr) and hw1 (`ast.walk(a)` -> `[a]`), KILLED. The subscript `env[0]` and its int constant 0: none: env holds at most one item for every source that compiles (a repeated keyword is a SyntaxError, pinned in T9 `test_spawn_tables`; every tracked .py compiles, test_safety L114-128), so any index of a one-item list is the same item. The other calls: none: isinstance is the keyed test@+3.1; `_child_env_call` and `_isolating` have their own keys; `any` is the keyed test@+11.1.
- `_wider_spawns` other-call 9: hand rows hw2 (`ast.walk(node)` -> `node.body`) and ha1 (tuple -> `ast.FunctionDef`), KILLED. Rest: none: append/parse/walk of the module and the scope call are pinned by every flagged case and T10.

Equivalent, not run as a row (04): M1b (`dont_inherit=True` -> `False`): mutants.py has no `from __future__` import (L47-58 at 37af812 are stdlib imports only; `grep -n __future__` finds none), so `compile` inherits no future flags whether the value is True or False, for every input.

Mutants (04 Guardrail tests, step 7). Run at the build commit 37af812 (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (byte-equal to 37af812: `git status --porcelain` was empty before each run, and each run's CLEAN line says `0 lines`). Rows file per chunk `/tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-NN.json` and the cell file `/tmp/scratch/i2-141-r1-6hgrcqk8/gen/meta.json`, written by `/tmp/scratch/i2-141-r1-6hgrcqk8/gen/gen_rows.py 37af812 /tmp/scratch/i2-141-r1-6hgrcqk8/gen`, which exits 1 unless each anchor occurs exactly once in its file at 37af812 and differs from its replacement (it printed `rows 60 chunks 16`, exit 0). Runner call 1 (`--paths tests/test_stale_bytecode.py`): one row per printed conjunct key (38) plus hand rows M1, M1c, M2, M4, M5, M6, M7, M8, M8b, hw1, hw2, ha1, hs1, hs2, hi1, hi2, hb1, ht1, M10, M11 (20). Runner call 2 (`--paths tests/test_pipeline_check.py -k i_flag_rule`): M9, M9b. `swap` is `and` <-> `or` and `drop` removes one operand of the BoolOp, as in earlier items' tables. Container worker restarts kill commands over about 10 minutes, so the rows ran as 16 runner runs of at most 4 rows, one per command, each with its own BASE and its own `Mutant base:` / `Mutant rows:` pair and table. The tables are made from the runner output by `/tmp/scratch/i2-141-r1-6hgrcqk8/gen/mktable.py 16`, which also checks that each 04-named killer is in that row's failed set (column 5; it printed `CHECK ALL KILLED BY 04 KILLER`). Every call-1 BASE is `48 ids | 37af8127171c | 48 passed, 0 skipped`; call 2's is `1 ids | 37af8127171c | 1 passed, 0 skipped`. Result: all rows KILLED, 0 SURVIVED, 0 ERROR.

Each run's env line is the runner's `ENV True <prefix>` line (in the fences); the runner command itself carried the env line pasted above (`True /tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx`).

Chunk 01 (07:12:00 to 07:12:30 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-01.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01/tmpr4sgb6ha/pyc-base-a8b34vzt
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
fs01 KILLED | 32 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01/tmpr4sgb6ha/pyc-0-2_cr_05l
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d12]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs02 KILLED | 32 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01/tmpr4sgb6ha/pyc-1-d_klesyj
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d12]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs03 KILLED | 30 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01/tmpr4sgb6ha/pyc-2-l92biu4l
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs04 KILLED | 32 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-01/tmpr4sgb6ha/pyc-3-xwrlv39b
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d12]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d13]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fixture_scope/test@+2.1:negate | fs01 | `dec if isinstance(...)` -> `if not isinstance(...)` | KILLED 32 of 48 | d1: yes | 32 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/test@+3.1:negate | fs02 | `if call` -> `if not call` | KILLED 32 of 48 | d1: yes | 32 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/test@+4.1:negate | fs03 | `if isinstance(f, ast.Attribute)` -> `if not ...` | KILLED 30 of 48 | d1: yes | 30 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/cmp@+5.1:eq | fs04 | `!=` -> `==` | KILLED 32 of 48 | d1: yes | 32 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |

Chunk 02 (07:12:39 to 07:13:01 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-02.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02/tmp18_2y0to/pyc-base-385up_ii
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
fs05 KILLED | 26 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02/tmp18_2y0to/pyc-0-kftqmg2m
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs06 KILLED | 8 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02/tmp18_2y0to/pyc-1-4lofav_w
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs07 KILLED | 7 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02/tmp18_2y0to/pyc-2-9_w9scaj
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs08 KILLED | 21 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-02/tmp18_2y0to/pyc-3-0lfuwv6y
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fixture_scope/cmp@+7.1:is-not | fs05 | `is None` -> `is not None` | KILLED 26 of 48 | d1: yes | 26 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/test@+9.1:negate | fs06 | `if call.args` -> `if not call.args` | KILLED 8 of 48 | d3: yes | 8 ids, first test_fixture_scope_table[d3], test_fixture_scope_table[d5] (whole list in the fence) |
| _fixture_scope/cmp@+12.1:is-not | fs07 | `is None` -> `is not None` | KILLED 7 of 48 | d9: yes | 7 ids, first test_fixture_scope_table[d5], test_fixture_scope_table[d8] (whole list in the fence) |
| _fixture_scope/cmp@+14.1:ne | fs08 | `==` -> `!=` | KILLED 21 of 48 | d9: yes | 21 ids, first test_fixture_scope_table[d11], test_fixture_scope_table[d15] (whole list in the fence) |

Chunk 03 (07:13:04 to 07:13:29 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-03.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03/tmpz5mi3j_b/pyc-base-7s0vj1qo
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
fs09 KILLED | 20 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03/tmpz5mi3j_b/pyc-0-bw7v48py
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs10 KILLED | 2 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03/tmpz5mi3j_b/pyc-1-0zkndqfm
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs11 KILLED | 18 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03/tmpz5mi3j_b/pyc-2-477ufiew
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
fs12 KILLED | 20 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-03/tmpz5mi3j_b/pyc-3-kxfmcdlx
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fixture_scope/and@+15.1:swap | fs09 | `and` -> `or` | KILLED 20 of 48 | d6 d11: yes | 20 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/opnd@+15.1:drop | fs10 | drop `isinstance(kw.value, ast.Constant)` | KILLED 2 of 48 | d6: yes | test_fixture_scope_table[d6], test_wider_spawn_check_flags_synthetic[s3] |
| _fixture_scope/opnd@+15.2:drop | fs11 | drop `kw.value.value == "function"` | KILLED 18 of 48 | d4: yes | 18 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/cmp@+15.1:ne | fs12 | `==` -> `!=` | KILLED 20 of 48 | d5: yes | 20 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |

Chunk 04 (07:13:29 to 07:13:53 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-04.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04/tmpsx9o0c11/pyc-base-onw9dchi
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
ce01 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04/tmpsx9o0c11/pyc-0-yjtqgd12
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ce02 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04/tmpsx9o0c11/pyc-1-zcknynrx
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ce03 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04/tmpsx9o0c11/pyc-2-m5vum618
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ce04 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-04/tmpsx9o0c11/pyc-3-okcvsf_7
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _child_env_call/and@+2.1:swap | ce01 | both `and` -> `or` | KILLED 3 of 48 | s9: yes | test_wider_spawn_check_flags_synthetic[s11], test_wider_spawn_check_flags_synthetic[s12], test_wider_spawn_check_flags_synthetic[s9] |
| _child_env_call/opnd@+2.1:drop | ce02 | drop `isinstance(node, ast.Call)` | KILLED 1 of 48 | s9: yes | test_wider_spawn_check_flags_synthetic[s9] |
| _child_env_call/opnd@+2.2:drop | ce03 | drop `isinstance(node.func, ast.Name)` | KILLED 1 of 48 | s12: yes | test_wider_spawn_check_flags_synthetic[s12] |
| _child_env_call/opnd@+2.3:drop | ce04 | drop `node.func.id == "child_env"` | KILLED 1 of 48 | s11: yes | test_wider_spawn_check_flags_synthetic[s11] |

Chunk 05 (07:14:00 to 07:14:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-05.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05/tmpa_ecf9qb/pyc-base-7fwus_qz
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
ce05 KILLED | 5 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05/tmpa_ecf9qb/pyc-0-1nu36hwn
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
is01 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05/tmpa_ecf9qb/pyc-1-is3vi0xq
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
is02 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05/tmpa_ecf9qb/pyc-2-_oy39l9h
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
is03 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-05/tmpa_ecf9qb/pyc-3-j8n4d5pj
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _child_env_call/cmp@+2.1:ne | ce05 | `==` -> `!=` | KILLED 5 of 48 | s2: yes | 5 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s11] (whole list in the fence) |
| _isolating/and@+2.1:swap | is01 | `and` -> `or` | KILLED 4 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s2], test_wider_spawn_check_flags_synthetic[s5] |
| _isolating/opnd@+2.1:drop | is02 | drop `isinstance(node, ast.Constant)` | KILLED 4 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s2], test_wider_spawn_check_flags_synthetic[s5] |
| _isolating/opnd@+2.2:drop | is03 | drop `isinstance(node.value, str)` | KILLED 1 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s2] |

Chunk 06 (07:14:25 to 07:14:50 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-06.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06/tmpqdqd0vi5/pyc-base-2xfuqjsy
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
is04 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06/tmpqdqd0vi5/pyc-0-sghvq_fd
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
is05 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06/tmpqdqd0vi5/pyc-1-pvsoww18
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
is06 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06/tmpqdqd0vi5/pyc-2-amd0vn4o
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
is07 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-06/tmpqdqd0vi5/pyc-3-2nlof1se
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _isolating/and@+3.1:swap | is04 | `and` -> `or` | KILLED 1 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s2] |
| _isolating/opnd@+3.1:drop | is05 | drop `s[:1] == "-"` | KILLED 1 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s2] |
| _isolating/cmp@+3.1:ne | is06 | `==` -> `!=` | KILLED 4 of 48 | s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s2], test_wider_spawn_check_flags_synthetic[s5] |
| _isolating/opnd@+3.2:drop | is07 | drop `bool(ISOLATE & ...)` | KILLED 1 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s2] |

Chunk 07 (07:14:50 to 07:15:13 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-07.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07/tmp_odz3fad/pyc-base-kwlv8hb0
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
sp01 KILLED | 17 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07/tmp_odz3fad/pyc-0-kni2us4e
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp02 KILLED | 17 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07/tmp_odz3fad/pyc-1-gxsfh0yq
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp03 KILLED | 17 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07/tmp_odz3fad/pyc-2-dq8kvw4x
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp04 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-07/tmp_odz3fad/pyc-3-gczofp2o
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/test@+3.1:negate | sp01 | `if isinstance(f, ast.Attribute)` -> `if not ...` | KILLED 17 of 48 | s1: yes | 17 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _spawn_problem/cmp@+4.1:not-in | sp02 | `in` -> `not in` | KILLED 17 of 48 | s1 s2: yes | 17 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _spawn_problem/cmp@+6.1:in | sp03 | `not in` -> `in` | KILLED 17 of 48 | s1: yes | 17 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _spawn_problem/cmp@+8.1:ne | sp04 | `==` -> `!=` | KILLED 4 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s2], test_wider_spawn_check_flags_synthetic[s5] |

Chunk 08 (07:15:13 to 07:15:37 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-08.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08/tmpj9k_rs4s/pyc-base-o5mi0faw
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
sp05 KILLED | 10 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08/tmpj9k_rs4s/pyc-0-iu3bxmde
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp06 KILLED | 7 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08/tmpj9k_rs4s/pyc-1-ueyiphx0
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp07 KILLED | 11 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08/tmpj9k_rs4s/pyc-2-9xxc6yop
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp08 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-08/tmpj9k_rs4s/pyc-3-nja20zf1
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/or@+9.1:swap | sp05 | `or` -> `and` | KILLED 10 of 48 | s1: yes | 10 ids, first test_wider_spawn_check_flags_synthetic[s11], test_wider_spawn_check_flags_synthetic[s12] (whole list in the fence) |
| _spawn_problem/opnd@+9.1:drop | sp06 | drop `not env` | KILLED 7 of 48 | s1: yes | 7 ids, first test_wider_spawn_check_flags_synthetic[s15], test_wider_spawn_check_flags_synthetic[s16] (whole list in the fence) |
| _spawn_problem/not@+9.1:drop | sp07 | `not env` -> `env` | KILLED 11 of 48 | s2: yes | 11 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/opnd@+9.2:drop | sp08 | drop `not _child_env_call(env[0])` (03 M3) | KILLED 3 of 48 | s9: yes | test_wider_spawn_check_flags_synthetic[s11], test_wider_spawn_check_flags_synthetic[s12], test_wider_spawn_check_flags_synthetic[s9] |

Chunk 09 (07:15:41 to 07:16:06 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-09.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09/tmplgqn6qrq/pyc-base-kezj2u13
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
sp09 KILLED | 7 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09/tmplgqn6qrq/pyc-0-z4ql5l21
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
sp10 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09/tmplgqn6qrq/pyc-1-_cp5csym
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ws01 KILLED | 20 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09/tmplgqn6qrq/pyc-2-mclm26ig
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ws02 KILLED | 20 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-09/tmplgqn6qrq/pyc-3-nq_7amhy
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/not@+9.2:drop | sp09 | `not _child_env_call(...)` -> `_child_env_call(...)` | KILLED 7 of 48 | s2: yes | 7 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s11] (whole list in the fence) |
| _spawn_problem/test@+11.1:negate | sp10 | `if any(...)` -> `if not any(...)` | KILLED 4 of 48 | s2 s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s2], test_wider_spawn_check_flags_synthetic[s5] |
| _wider_spawns/not@+4.1:drop | ws01 | `if not isinstance` -> `if isinstance` | KILLED 20 of 48 | s1 T10: yes | 20 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _wider_spawns/cmp@+6.1:in | ws02 | `not in` -> `in` | KILLED 20 of 48 | s1 s6 T10: yes | 20 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |

Chunk 10 (07:16:06 to 07:16:30 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-10.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE scripts/mutants.py sha256 1d666af097d99c367f8b2192e9833e79903d6b55baf4205189cce6ba0ab4657d == 37af8127171c:scripts/mutants.py
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10/tmp62pg7ilh/pyc-base-ur5xc1oc
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
ws03 KILLED | 17 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10/tmp62pg7ilh/pyc-0-sum1z3mj
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ws04 KILLED | 17 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10/tmp62pg7ilh/pyc-1-obfjtng1
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
M1 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10/tmp62pg7ilh/pyc-2-c76nthpr
    FAILED tests.test_stale_bytecode::test_mutants_help_writes_no_pyc[isolated]
    FAILED tests.test_stale_bytecode::test_mutants_help_writes_no_pyc[plain]
    FAILED tests.test_stale_bytecode::test_mutants_import_writes_no_pg_pyc
    FAILED tests.test_stale_bytecode::test_mutants_never_reads_stale_pg_pyc
RESTORED scripts/mutants.py sha256 1d666af097d9
M1c KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-10/tmp62pg7ilh/pyc-3-9ufor0z9
    FAILED tests.test_stale_bytecode::test_mutants_import_writes_no_pg_pyc
RESTORED scripts/mutants.py sha256 1d666af097d9
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _wider_spawns/test@+10.1:negate | ws03 | `if isinstance(sub, ...)` -> `if not ...` | KILLED 17 of 48 | s1: yes | 17 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _wider_spawns/test@+11.1:negate | ws04 | `if why:` -> `if not why:` | KILLED 17 of 48 | s2: yes | 17 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| M1 | M1 | load back to `_spec.loader.exec_module(_pg)` | KILLED 4 of 48 | T1p T1i T2 T3: yes | test_mutants_help_writes_no_pyc[isolated], test_mutants_help_writes_no_pyc[plain], test_mutants_import_writes_no_pg_pyc, test_mutants_never_reads_stale_pg_pyc |
| M1c | M1c | `module_from_spec(_spec)` -> `type(sys)("probe_guardrails")` | KILLED 1 of 48 | T2: yes | test_mutants_import_writes_no_pg_pyc |

Chunk 11 (07:16:30 to 07:16:52 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-11.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11/tmp3r1czd1u/pyc-base-whwedijv
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
M2 KILLED | 17 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11/tmp3r1czd1u/pyc-0-215jz__b
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
M4 KILLED | 2 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11/tmp3r1czd1u/pyc-1-rf3lhtkb
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
M5 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11/tmp3r1czd1u/pyc-2-lr8v8ogl
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
M6 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-11/tmp3r1czd1u/pyc-3-ic6m_32z
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M2 | M2 | `if "wider" not in [...]:` -> `if True:` | KILLED 17 of 48 | s1: yes | 17 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| M4 | M4 | non-literal scope read as function | KILLED 2 of 48 | d6 s3: yes | test_fixture_scope_table[d6], test_wider_spawn_check_flags_synthetic[s3] |
| M5 | M5 | `_fixture_scope` last `return "function"` -> `"wider"` | KILLED 4 of 48 | d9 s4: yes | test_fixture_scope_table[d3], test_fixture_scope_table[d9], test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s4] |
| M6 | M6 | `if any(_isolating(n) ...)` -> `if False:` | KILLED 3 of 48 | s5 s10 s13: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s5] |

Chunk 12 (07:16:53 to 07:17:18 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-12.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12/tmpmqoupn8i/pyc-base-_550jn4g
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
M7 KILLED | 2 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12/tmpmqoupn8i/pyc-0-2v9c4w5c
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
M8 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12/tmpmqoupn8i/pyc-1-j3jpit5m
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
M8b KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12/tmpmqoupn8i/pyc-2-i811v6aq
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
hw1 KILLED | 2 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-12/tmpmqoupn8i/pyc-3-f6e3iew1
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M7 | M7 | `if name in ALWAYS_SPAWNS:` -> `if False:` | KILLED 2 of 48 | s7 s14: yes | test_wider_spawn_check_flags_synthetic[s14], test_wider_spawn_check_flags_synthetic[s7] |
| M8 | M8 | `getattr(f, "id", None)` -> `None` in `_spawn_problem` | KILLED 1 of 48 | s8: yes | test_wider_spawn_check_flags_synthetic[s8] |
| M8b | M8b | `getattr(f, "id", None)` -> `None` in `_fixture_scope` | KILLED 3 of 48 | d2: yes | test_fixture_scope_table[d15], test_fixture_scope_table[d2], test_wider_spawn_check_flags_synthetic[s8] |
| hw1 | hw1 | `for n in ast.walk(a))` -> `for n in [a])` | KILLED 2 of 48 | s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s5] |

Chunk 13 (07:17:23 to 07:17:46 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-13.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13/tmpef4k_8xt/pyc-base-fd2qvngh
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
hw2 KILLED | 15 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13/tmpef4k_8xt/pyc-0-9be81yht
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ha1 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13/tmpef4k_8xt/pyc-1-xisocrsn
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
hs1 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13/tmpef4k_8xt/pyc-2-j4yd8wul
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
hs2 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-13/tmpef4k_8xt/pyc-3-66z90j9k
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| hw2 | hw2 | `ast.walk(node)` -> `node.body` | KILLED 15 of 48 | s1: yes | 15 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s11] (whole list in the fence) |
| ha1 | ha1 | `(ast.FunctionDef, ast.AsyncFunctionDef)` -> `ast.FunctionDef` | KILLED 1 of 48 | s18: yes | test_wider_spawn_check_flags_synthetic[s18] |
| hs1 | hs1 | `s[:1] == "-"` -> `s == "-"` | KILLED 3 of 48 | s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s5] |
| hs2 | hs2 | `s[1:])))` -> `s)))` | KILLED 3 of 48 | s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s5] |

Chunk 14 (07:17:46 to 07:18:08 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-14.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14/tmply4o8m91/pyc-base-ewbds0vt
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
hi1 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14/tmply4o8m91/pyc-0-f71dtll5
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
hi2 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14/tmply4o8m91/pyc-1-ragjarwv
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
hb1 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14/tmply4o8m91/pyc-2-5b1ju4oe
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ht1 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-14/tmply4o8m91/pyc-3-3mjr5z4g
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| hi1 | hi1 | `s[:1]` -> `s[:2]` | KILLED 3 of 48 | s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s5] |
| hi2 | hi2 | `s[1:]` -> `s[2:]` | KILLED 3 of 48 | s5: yes | test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13], test_wider_spawn_check_flags_synthetic[s5] |
| hb1 | hb1 | `ISOLATE & set(` -> `ISOLATE | set(` | KILLED 1 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s2] |
| ht1 | ht1 | `itertools.takewhile` -> `filter` | KILLED 1 of 48 | s2: yes | test_wider_spawn_check_flags_synthetic[s2] |

Chunk 15 (07:18:08 to 07:18:22 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-15.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-15 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-15
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 37af8127171c:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-15/tmpuh8y6o9k/pyc-base-lw0cz8ve
BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped
M10 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-15/tmpuh8y6o9k/pyc-0-arwzop07
    FAILED tests.test_stale_bytecode::test_child_env_helper
RESTORED tests/conftest.py sha256 8572a3654b36
M11 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-15/tmpuh8y6o9k/pyc-1-h5ybdfik
    FAILED tests.test_stale_bytecode::test_child_env_helper
RESTORED tests/conftest.py sha256 8572a3654b36
ROWS 2
mutants exit 0
```

Mutant base: 48 ids at 37af8127171c
Mutant rows: 2

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M10 | M10 | child_env without the PYTHONDONTWRITEBYTECODE key | KILLED 1 of 48 | T6: yes | test_child_env_helper |
| M11 | M11 | child_env order back to 03's (guard before extra) | KILLED 1 of 48 | T6: yes | test_child_env_helper |

Chunk 16 (07:18:22 to 07:18:30 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/mutants.py --ref 37af812 --rows /tmp/scratch/i2-141-r1-6hgrcqk8/gen/chunk-16.json --scratch /tmp/scratch/i2-141-r1-6hgrcqk8/mut-16 --timeout 300 --paths tests/test_pipeline_check.py -k i_flag_rule`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r1-6hgrcqk8/mut-16
REF 37af812 = 37af8127171c8c87c92af73717d089f2aa18d29c
FILE .claude/agents/a1-auditor.md sha256 9f453c2d878141b6fbd24fce5678da4a0e78a6c884bb6336b759640682f44728 == 37af8127171c:.claude/agents/a1-auditor.md
FILE .claude/agents/i3-verifier.md sha256 369e22407b80c9ca07b5877eefeec99be594d7a34000908dc7e962971473a1c0 == 37af8127171c:.claude/agents/i3-verifier.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 37af8127171c:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 37af8127171c:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 6f5635defaf6d7bf0f7784883e80d156cc15d68637086708fa8cb59576562786 == 37af8127171c:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k i_flag_rule
ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-16/tmpkaoz2y3p/pyc-base-2navytrz
BASE exit 0 | 1 ids | 37af8127171c | 1 passed, 0 skipped
M9 KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-16/tmpkaoz2y3p/pyc-0-8ftkay9b
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/a1-auditor.md sha256 9f453c2d8781
M9b KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i2-141-r1-6hgrcqk8/mut-16/tmpkaoz2y3p/pyc-1-88k6gj1m
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/i3-verifier.md sha256 369e22407b80
ROWS 2
mutants exit 0
```

Mutant base: 1 ids at 37af8127171c
Mutant rows: 2

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M9 | M9 | I_FLAG_RULE deleted from a1-auditor.md | KILLED 1 of 1 | T11: yes | test_i_flag_rule_in_three_agents |
| M9b | M9b | `(item 107). Under` -> `(item 107).  Under` (adjacency broken) | KILLED 1 of 1 | T11: yes | test_i_flag_rule_in_three_agents |

Compound checks, `--check` against this 05 (item 125; each must exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _fixture_scope --check work/141/05-build-report.md; echo "exit $?"
_fixture_scope/test@+2.1:negate isinstance(dec, ast.Call)
_fixture_scope/test@+3.1:negate call
_fixture_scope/test@+4.1:negate isinstance(f, ast.Attribute)
_fixture_scope/cmp@+5.1:eq name != "fixture"
_fixture_scope/cmp@+7.1:is-not call is None
_fixture_scope/test@+9.1:negate call.args
_fixture_scope/cmp@+12.1:is-not kw.arg is None
_fixture_scope/cmp@+14.1:ne kw.arg == "scope"
_fixture_scope/and@+15.1:swap isinstance(kw.value, ast.Constant) and kw.value.value == "function"
_fixture_scope/opnd@+15.1:drop isinstance(kw.value, ast.Constant)
_fixture_scope/opnd@+15.2:drop kw.value.value == "function"
_fixture_scope/cmp@+15.1:ne kw.value.value == "function"
NOT LISTED other-call 4
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _child_env_call --check work/141/05-build-report.md; echo "exit $?"
_child_env_call/and@+2.1:swap isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "child_env"
_child_env_call/opnd@+2.1:drop isinstance(node, ast.Call)
_child_env_call/opnd@+2.2:drop isinstance(node.func, ast.Name)
_child_env_call/opnd@+2.3:drop node.func.id == "child_env"
_child_env_call/cmp@+2.1:ne node.func.id == "child_env"
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
CHECK 5 of 5 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _isolating --check work/141/05-build-report.md; echo "exit $?"
_isolating/and@+2.1:swap isinstance(node, ast.Constant) and isinstance(node.value, str)
_isolating/opnd@+2.1:drop isinstance(node, ast.Constant)
_isolating/opnd@+2.2:drop isinstance(node.value, str)
_isolating/and@+3.1:swap s[:1] == "-" and bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
_isolating/opnd@+3.1:drop s[:1] == "-"
_isolating/cmp@+3.1:ne s[:1] == "-"
_isolating/opnd@+3.2:drop bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
NOT LISTED other-call 5
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 7
CHECK 7 of 7 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_problem --check work/141/05-build-report.md; echo "exit $?"
_spawn_problem/test@+3.1:negate isinstance(f, ast.Attribute)
_spawn_problem/cmp@+4.1:not-in name in ALWAYS_SPAWNS
_spawn_problem/cmp@+6.1:in name not in ENV_SPAWNS
_spawn_problem/cmp@+8.1:ne kw.arg == "env"
_spawn_problem/or@+9.1:swap not env or not _child_env_call(env[0])
_spawn_problem/opnd@+9.1:drop not env
_spawn_problem/not@+9.1:drop not env
_spawn_problem/opnd@+9.2:drop not _child_env_call(env[0])
_spawn_problem/not@+9.2:drop not _child_env_call(env[0])
_spawn_problem/test@+11.1:negate any(_isolating(n) for a in call.args for n in ast.walk(a))
NOT LISTED other-call 6
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 10
CHECK 10 of 10 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/conjuncts.py tests/test_stale_bytecode.py _wider_spawns --check work/141/05-build-report.md; echo "exit $?"
_wider_spawns/not@+4.1:drop not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
_wider_spawns/cmp@+6.1:in "wider" not in [_fixture_scope(d) for d in node.decorator_list]
_wider_spawns/test@+10.1:negate isinstance(sub, ast.Call)
_wider_spawns/test@+11.1:negate why
NOT LISTED other-call 9
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
```

check_pipeline (04 Runs 6), after the mutants, before the log line (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r1-6hgrcqk8/pyc-ei0q8fwx python3 scripts/check_pipeline.py`, exit 1), lines naming 141 and the summary lines that fail:
```
141: in progress (FULL: next 06)
I3 FAIL: 122
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 141 (no log line for I2)
UNTRACKED CHANGE: none
SKIPPED: none
```
The 122 lines are the known parked item (item 071); `INCOMPLETE: 141 (no log line for I2)` closes with the I2 log line written after this file.

## Test output (round 2, pasted)

### Round 2 build
Send-back: work/141/06-verification.md round 1 (I3 FAIL, 92bdbb8), Problems 1-4; plan: work/141/04-build-plan.md `## Round 2 (I1, 2026-12-09)` (I1, FIT WITH CHANGES | 2 files planned, 8e54b5a). Branch daily-fixes/2026-12-08, HEAD at round 2 start `8e54b5a0fed137f6e296334d280cb5af42fba3d7`. Scratch dir (mkdtemp, prefix `i2-141-r2-`, dir /tmp/scratch): `/tmp/scratch/i2-141-r2-nqml85h7`. Nothing under ccbot/, config/, scripts/, .claude/ or templates/ changes.

Environment (RI-015, item 107). The pyc dir was made by the same mkdtemp command (prefix `pyc-`) inside the scratch dir; every python3/pytest/conjuncts/mutants command of this round below carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il
```
(One earlier command of this round, the first `pytest tests/test_stale_bytecode.py` after the edits, ran with `PYTHONDONTWRITEBYTECODE=1` but before this pyc dir existed; it wrote no pyc. No command of this round ran without `PYTHONDONTWRITEBYTECODE=1`.)

Changes (exactly 04 round 2 Files 1-2; the code blocks were pasted byte for byte from 04, none adjusted):
- tests/test_stale_bytecode.py: `SHELL_KEYS = ("shell", "executable")` with its comment after `ISOLATE`; new helpers `_argv`, `_sys_executable`, `_spawn_aliases` between `_isolating` and `_spawn_problem`; `_spawn_problem(call, renamed)` and `_wider_spawns` replaced by 04's text; `_fixture_scope`, `_child_env_call`, `_isolating` and the four tables unchanged. `SHELL, ARGV = ...` next to `NO_CE, NO_ENV, I_ARGV`. SYNTH: s2 loses `-1` (body now `R([PY, "-B", "-Wignore::ImportWarning", "-c", "pI"], CE)`); rows s20-s43 added with 04 T8's bodies and whys (s41-s43 written as plain strings, since they hold no `{}` field; s40 keeps the f-string for `{PY}`). T8 docstring "141 T8: a row with a why is flagged with it; a row with None is not." T9 gains `assert SHELL_KEYS == ("shell", "executable")`. New T12 `test_isolating_table[i1..i17]` with 04's 17 rows and `assert _isolating(ast.parse(expr, mode="eval").body) is want`.
- tests/conftest.py: comment only. The sentence "It accepts only argv [sys.executable, <str literals>] with no shell=, executable= or ** keyword, and it does not read what that child program runs (item 141 round 2)." follows "...not a helper that spawns (item 141)." word for word, wrapped as `# ` lines of 91, 114 and 34 characters (the lines above are at most 116). No code change.

Limit (round 2, copied word for word from 04 round 2; replaces round 1's Limit): a text pin proves the sentence exists, not that a manual command obeyed it. The static check reads spawn calls written inside a wider fixture's own def only, not fixture -> helper -> subprocess. It matches a spawn by its last name or a `from ... import ... as` alias of it; a spawn bound by assignment, `functools.partial` or `getattr` is not matched, because following a value through names is data flow that a per-call AST check cannot see. For a matched spawn it accepts only env=child_env(), argv `[sys.executable, <str literals>...]` and no shell=, executable= or ** keyword; it does not read what that child program then runs (its -c code, script or modules), the same reach as the helper limit. multiprocessing and concurrent.futures process pools are not listed: their child command line copies the parent's -B, -I and -E through subprocess._args_from_interpreter_flags (multiprocessing/spawn.py get_command_line), so their children write bytecode only when the parent does.

Connectivity (round 2):
- [x] every new function/rule is used: `_spawn_aliases` is called by `_wider_spawns` (its map passed to `_spawn_problem`); `_argv` and `_sys_executable` by `_spawn_problem`; `SHELL_KEYS` by `_spawn_problem` and pinned in T9; `SHELL`, `ARGV` by SYNTH rows; T12 calls `_isolating`.
- [x] inputs/outputs: inputs are synthetic sources (T8, T12) and the tests/ tree (T10); outputs are pytest pass/fail and the T10 printed list (below).
- [x] every branch ends in a defined result: `_spawn_problem` returns one of five reasons or None on every path; an unknown argv shape (Name, Starred, non-str element, missing argv, extra positional, `args=` plus a positional) is refused with `argv not [sys.executable, str literals]`; `shell=`/`executable=`/`**`/`create_subprocess_shell` refused with `shell, executable= or ** keyword`; an alias of a non-spawn name keeps its written name (s41 flagged).
- [x] no leftover TODOs or unused files. Missing-data grep: `grep -rnE "<pattern>" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/ config/` printed nothing (exit 0), so 0 new or changed hits. `git diff -U0 HEAD -- tests | grep '^+' | grep -nE "<pattern>|: (float|int) = [0-9]|TODO|FIXME"` printed nothing (`grep exit 1`). `git diff -U0 HEAD -- tests | grep '^+' | grep -nE "[^-=!<>]\s(<|>)\s"` printed nothing (`cmp grep exit 1`): no `<`/`>` test that could pass on NaN; no dataclass field.

Run 2 selection (04 round 2 Runs: as round 1 Runs 2, plus `isolating_table`), before the build commit:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 -m pytest -q -p no:cacheprovider tests/test_stale_bytecode.py tests/test_pipeline_check.py -k "stale or child_env or i_flag or bytecode or env_fact or isolating_table"
........................................................................ [ 77%]
.....................                                                    [100%]
93 passed, 845 deselected in 4.55s
```
93 = round 1's 52 + 24 (s20-s43) + 17 (i1-i17). T10 list and T4 params (`-rA`, filtered by `grep -E "wider fixtures|PASSED|SKIPPED|FAILED|passed"`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 -m pytest -q -p no:cacheprovider -rA tests/test_stale_bytecode.py -k "wider_fixtures_use_child_env or isolated_cli_guard"
wider fixtures: ['tests/conftest.py::runs', 'tests/conftest.py::synth_a', 'tests/test_realtest.py::bac', 'tests/test_realtest.py::data_root', 'tests/test_report.py::infeasible_csv', 'tests/test_report.py::quick']
PASSED tests/test_stale_bytecode.py::test_isolated_cli_guard[current]
PASSED tests/test_stale_bytecode.py::test_isolated_cli_guard[oldest]
PASSED tests/test_stale_bytecode.py::test_wider_fixtures_use_child_env
3 passed, 86 deselected in 0.57s
```
Feasibility (RI-001): the same 6 wider fixtures, 0 flagged (T10 passes with `flagged == []`), so the new refusals fire on no real fixture; each new refusal fires on its synthetic row (T8 s20-s43 pass, `grep -cE "^PASSED"` over `-rA -k "flags_synthetic or isolating_table"` printed `60` = 43 + 17). I3's shapes: k1 = s20, k2 = s30, k3 = s34, k5 = s5 flagged; k4 = s38 not flagged (all pass as written).

Python 3.10/3.11 (Runs 3): `which python3.10` printed nothing; `which python3.11` printed `/usr/bin/python3.11`; `tests/test_safety.py::test_every_py_compiles_on_oldest_python` passed (`PASSED tests/test_safety.py::test_every_py_compiles_on_oldest_python`, `1 passed, 8 deselected in 0.26s`). T4[oldest] RAN and passed (above). No py_compile was run. Done line and red run not repeated (04 round 2: scripts/mutants.py unchanged since 37af812).

Compound checks (04 round 2 Guardrail tests), lister output before the build commit (the build commit holds these same bytes; the re-run at the build sha, with `--check`, follows in the mutants part). CONJUNCTS printed vs I1's predictions: `_fixture_scope` 12 (12), `_child_env_call` 5 (5), `_isolating` 7 (7), `_argv` 10 (10), `_sys_executable` 6 (6), `_spawn_aliases` 5 (5), `_spawn_problem` 29 (29), `_wider_spawns` 4 (4). Every printed key is a key in 04's tables and every 04 key is printed; NOT LISTED counts equal 04's predictions (`_argv` other-call 2, subscript 2, int-constant 3; `_sys_executable` other-call 2; `_spawn_aliases` other-call 2, binop 1; `_spawn_problem` other-call 12, subscript 3, int-constant 3; `_wider_spawns` other-call 10). No mismatch, so nothing goes back to I1.

File count (item 123), this round, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/conftest.py
 M tests/test_stale_bytecode.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both listed paths are this round's own edits; 2 equals 04 round 2's "2 files planned".

Build part written before the build commit; the full suite, compound checks, mutants and check_pipeline follow it (items 053/124).

### Round 2 mutants, suite and checks
Build commit: `09546bc12e10bc4086f5eabd728550720edd90b3` (09546bc; code + this 05's round 2 build part, items 053/124). Every command below ran at that commit with the checkout clean outside work/ and logs/ (`git status --porcelain` printed nothing before the mutants and before the suite), using the pyc dir whose env line is pasted in the build part (`True /tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il`); no command of this round ran without `PYTHONDONTWRITEBYTECODE=1`, so no new pyc dir was needed.

Compound checks (04 round 2 Guardrail tests), lister output at the build sha (`git diff --quiet 09546bc -- tests/test_stale_bytecode.py tests/conftest.py` printed `diff exit 0`). CONJUNCTS 12, 5, 7, 10, 6, 5, 29, 4, equal to I1's predictions 12, 5, 7, 10, 6, 5, 29, 4 in the same order; every printed key is in 04's tables and every 04 key is printed (a script diff of the sorted printed keys against the rows file's keys printed nothing, `diff exit 0`, 78 keys). `child_env` prints `ERROR empty window` (exit 2), as 04 expects; M10 and M11 stand in for it.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _fixture_scope; echo "exit $?"
_fixture_scope/test@+2.1:negate isinstance(dec, ast.Call)
_fixture_scope/test@+3.1:negate call
_fixture_scope/test@+4.1:negate isinstance(f, ast.Attribute)
_fixture_scope/cmp@+5.1:eq name != "fixture"
_fixture_scope/cmp@+7.1:is-not call is None
_fixture_scope/test@+9.1:negate call.args
_fixture_scope/cmp@+12.1:is-not kw.arg is None
_fixture_scope/cmp@+14.1:ne kw.arg == "scope"
_fixture_scope/and@+15.1:swap isinstance(kw.value, ast.Constant) and kw.value.value == "function"
_fixture_scope/opnd@+15.1:drop isinstance(kw.value, ast.Constant)
_fixture_scope/opnd@+15.2:drop kw.value.value == "function"
_fixture_scope/cmp@+15.1:ne kw.value.value == "function"
NOT LISTED other-call 4
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _child_env_call; echo "exit $?"
_child_env_call/and@+2.1:swap isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "child_env"
_child_env_call/opnd@+2.1:drop isinstance(node, ast.Call)
_child_env_call/opnd@+2.2:drop isinstance(node.func, ast.Name)
_child_env_call/opnd@+2.3:drop node.func.id == "child_env"
_child_env_call/cmp@+2.1:ne node.func.id == "child_env"
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _isolating; echo "exit $?"
_isolating/and@+2.1:swap isinstance(node, ast.Constant) and isinstance(node.value, str)
_isolating/opnd@+2.1:drop isinstance(node, ast.Constant)
_isolating/opnd@+2.2:drop isinstance(node.value, str)
_isolating/and@+3.1:swap s[:1] == "-" and bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
_isolating/opnd@+3.1:drop s[:1] == "-"
_isolating/cmp@+3.1:ne s[:1] == "-"
_isolating/opnd@+3.2:drop bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
NOT LISTED other-call 5
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 7
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _argv; echo "exit $?"
_argv/cmp@+2.1:ne kw.arg == "args"
_argv/or@+3.1:swap name == "create_subprocess_exec" or len(parts) != 1 or not isinstance(parts[0], (ast.List, ast.Tuple))
_argv/opnd@+3.1:drop name == "create_subprocess_exec"
_argv/cmp@+3.1:ne name == "create_subprocess_exec"
_argv/opnd@+3.2:drop len(parts) != 1
_argv/cmp@+3.2:eq len(parts) != 1
_argv/cmp@+3.2:lt len(parts) != 1
_argv/cmp@+3.2:gt len(parts) != 1
_argv/opnd@+3.3:drop not isinstance(parts[0], (ast.List, ast.Tuple))
_argv/not@+3.1:drop not isinstance(parts[0], (ast.List, ast.Tuple))
NOT LISTED other-call 2
NOT LISTED subscript 2
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 3
CONJUNCTS 10
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _sys_executable; echo "exit $?"
_sys_executable/and@+2.1:swap isinstance(node, ast.Attribute) and node.attr == "executable" and getattr(node.value, "id", None) == "sys"
_sys_executable/opnd@+2.1:drop isinstance(node, ast.Attribute)
_sys_executable/opnd@+2.2:drop node.attr == "executable"
_sys_executable/cmp@+2.1:ne node.attr == "executable"
_sys_executable/opnd@+2.3:drop getattr(node.value, "id", None) == "sys"
_sys_executable/cmp@+2.2:ne getattr(node.value, "id", None) == "sys"
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 6
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_aliases; echo "exit $?"
_spawn_aliases/test@+3.1:negate isinstance(n, ast.ImportFrom)
_spawn_aliases/and@+4.1:swap a.asname and a.name in names
_spawn_aliases/opnd@+4.1:drop a.asname
_spawn_aliases/opnd@+4.2:drop a.name in names
_spawn_aliases/cmp@+4.1:not-in a.name in names
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_problem; echo "exit $?"
_spawn_problem/test@+3.1:negate isinstance(f, ast.Attribute)
_spawn_problem/cmp@+5.1:not-in name in ALWAYS_SPAWNS
_spawn_problem/cmp@+7.1:in name not in ENV_SPAWNS
_spawn_problem/cmp@+9.1:ne kw.arg == "env"
_spawn_problem/or@+10.1:swap not env or not _child_env_call(env[0])
_spawn_problem/opnd@+10.1:drop not env
_spawn_problem/not@+10.1:drop not env
_spawn_problem/opnd@+10.2:drop not _child_env_call(env[0])
_spawn_problem/not@+10.2:drop not _child_env_call(env[0])
_spawn_problem/or@+12.1:swap name == "create_subprocess_shell" or any(kw.arg is None or kw.arg in SHELL_KEYS for kw in call.keywords)
_spawn_problem/opnd@+12.1:drop name == "create_subprocess_shell"
_spawn_problem/cmp@+12.1:ne name == "create_subprocess_shell"
_spawn_problem/opnd@+12.2:drop any(kw.arg is None or kw.arg in SHELL_KEYS for kw in call.keywords)
_spawn_problem/or@+12.2:swap kw.arg is None or kw.arg in SHELL_KEYS
_spawn_problem/opnd@+12.3:drop kw.arg is None
_spawn_problem/cmp@+12.2:is-not kw.arg is None
_spawn_problem/opnd@+12.4:drop kw.arg in SHELL_KEYS
_spawn_problem/cmp@+12.3:not-in kw.arg in SHELL_KEYS
_spawn_problem/and@+15.1:swap isinstance(n, ast.Constant) and isinstance(n.value, str)
_spawn_problem/opnd@+15.1:drop isinstance(n, ast.Constant)
_spawn_problem/opnd@+15.2:drop isinstance(n.value, str)
_spawn_problem/or@+16.1:swap not argv or not _sys_executable(argv[0]) or not rest
_spawn_problem/opnd@+16.1:drop not argv
_spawn_problem/not@+16.1:drop not argv
_spawn_problem/opnd@+16.2:drop not _sys_executable(argv[0])
_spawn_problem/not@+16.2:drop not _sys_executable(argv[0])
_spawn_problem/opnd@+16.3:drop not rest
_spawn_problem/not@+16.3:drop not rest
_spawn_problem/test@+18.1:negate any(_isolating(n) for n in argv)
NOT LISTED other-call 12
NOT LISTED subscript 3
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 3
CONJUNCTS 29
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _wider_spawns; echo "exit $?"
_wider_spawns/not@+6.1:drop not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
_wider_spawns/cmp@+8.1:in "wider" not in [_fixture_scope(d) for d in node.decorator_list]
_wider_spawns/test@+12.1:negate isinstance(sub, ast.Call)
_wider_spawns/test@+13.1:negate why
NOT LISTED other-call 10
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/conftest.py child_env; echo "exit $?"
ERROR empty window: lines 23-25 in child_env
exit 2
```

NOT LISTED kinds with n > 0 (items 114, 125), each with hand rows or a reason (04 round 2's, checked against the code as built):
- `_fixture_scope` other-call 4: hand row M8b (`getattr(f, "id", None)` -> `None`), KILLED by d2. The 3 isinstance calls: none: each is the test or an operand of a keyed node (test@+2.1, test@+4.1, opnd@+15.1).
- `_child_env_call` other-call 2: none: both isinstance calls are operands with their own drop keys (opnd@+2.1, opnd@+2.2).
- `_isolating` other-call 5, subscript 2, binop 1, int-constant 2: hand rows hs1, hs2 (subscripts), hi1, hi2 (int constants), hb1 (binop), ht1 (takewhile), hp1 (`PY_FLAGS.__contains__` -> `str.isalpha`, I3's p3), hp2 (`-> ISOLATE.__contains__`), all KILLED with their 04 killers. Other calls: none: isinstance has drop keys (opnd@+2.1, opnd@+2.2); bool's operand is dropped by opnd@+3.2; set -> frozenset gives the same truth value for every input.
- `_argv` other-call 2, subscript 2, int-constant 3: hand rows hi5 (`!= 1` -> `!= 2`), hi6 (`isinstance(parts[0]` -> `parts[1]`), hi7 (`parts[0].elts` -> `parts[1].elts`), ha3 (`(ast.List, ast.Tuple)` -> `ast.List`), all KILLED. Other calls: none: len is an operand of the keyed cmp@+3.2; isinstance is the operand of not@+3.1 and opnd@+3.3.
- `_sys_executable` other-call 2: hand row M8c (`getattr(node.value, "id", None)` -> `node.value.id`), KILLED by s25. isinstance: none: operand with its own drop key (opnd@+2.1).
- `_spawn_aliases` other-call 2, binop 1: hand rows hb2 (`ENV_SPAWNS + ALWAYS_SPAWNS` -> `ENV_SPAWNS`, s43) and hw3 (`ast.walk(tree)` -> `tree.body`, s40), KILLED. isinstance: none: it is the keyed test@+3.
- `_spawn_problem` other-call 12, subscript 3, int-constant 3: hand rows M8 (getattr -> None, s8), M8d (`renamed.get(name, name)` -> `name`, s40), ha2 (`all(` -> `any(`, s27), hi3 (`argv[1:]` -> `argv[0:]`, s2), hi4 (`argv[0]` -> `argv[1]`, s2), all KILLED. `env[0]` and its 0: none: env holds at most one item for every source that compiles (a repeated keyword is a SyntaxError, pinned in T9 `test_spawn_tables`), so any index of a one-item list is the same item. Other calls: none: isinstance is the keyed test@+3; `_child_env_call`, `_argv`, `_sys_executable` and `_isolating` have their own keys; any (+12) is dropped by opnd@+12.2; the isinstance calls at +15 are operands with drop keys; any (+18) is the keyed test@+18.
- `_wider_spawns` other-call 10: hand rows hw2 (`ast.walk(node)` -> `node.body`, s1) and ha1 (tuple -> `ast.FunctionDef`, s18), KILLED. Rest: none: append/parse/walk of the module and the scope call are pinned by every flagged case and T10; `_spawn_aliases` has its own keys.
- Guard flags (04): SHELL_KEYS pinned whole by T9; hk1 (`("shell",)`, s35) and hk2 (`("executable",)`, s30 s36) KILLED.

Equivalent, not run as a row (04, round 1 reason unchanged): M1b (`dont_inherit=True` -> `False`): scripts/mutants.py has no `from __future__` import (`git diff --stat 37af812 09546bc -- scripts/` printed nothing), so `compile` inherits no future flags whether the value is True or False. No printed key is equivalent, so this run section has no `equivalent:` line.

Mutants (04 round 2 Mutant ids). Run at the build commit 09546bc with `scripts/mutants.py` from the checkout (unchanged since 37af812). Rows file per chunk `/tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-NN.json` and cell file `/tmp/scratch/i2-141-r2-nqml85h7/gen/meta.json`, written by `/tmp/scratch/i2-141-r2-nqml85h7/gen/gen_rows.py 09546bc /tmp/scratch/i2-141-r2-nqml85h7/gen`, which exits 1 unless each anchor occurs exactly once in its file at 09546bc and differs from its replacement, and reads M9's anchor (I_FLAG_RULE) from tests/test_pipeline_check.py at the sha by `ast.literal_eval` (it printed `rows 114 keyrows 78 hand 36 chunks 29`, exit 0). Runner call 1 (`--paths tests/test_stale_bytecode.py`, chunks 01-28): one row per printed conjunct key of the eight functions (78) plus hand rows M2, M4, M5, M6, M7, M8, M8b, M8c, M8d, M10, M11, hs1, hs2, hi1-hi7, hb1, hb2, ht1, hp1, hp2, hw2, hw3, ha1, ha2, ha3, hk1, hk2, M1, M1c (34). Runner call 2 (`--paths tests/test_pipeline_check.py -k i_flag_rule`, chunk 29): M9, M9b. `swap` is the operator swap (`and` <-> `or`; every operator of a 3-operand BoolOp, as round 1's ce01) and `drop` removes one operand of the BoolOp. Commands over about 10 minutes are killed by container restarts, so each chunk of at most 4 rows ran as its own command, each with its own BASE and its own `Mutant base:` / `Mutant rows:` pair and table. The tables are made from the runner output by `/tmp/scratch/i2-141-r2-nqml85h7/gen/mktable.py 29`, which also checks that every 04-named killer is in that row's failed set (column 5); it printed `CHECK rows 114 killed 114 ALL KILLED BY 04 KILLER`. Every call-1 BASE is `89 ids | 09546bc12e10 | 89 passed, 0 skipped`; call 2's is `1 ids | 09546bc12e10 | 1 passed, 0 skipped`. Result: 114 rows, all KILLED, 0 SURVIVED, 0 ERROR. I3's p3 (hp1) is KILLED by i6, i7, i8, i9 and s38.

Each run's env line is the runner's `ENV True <prefix>` line (in the fences); the runner command itself carried the env line pasted in the build part.

Chunk 01 (07:48:29 to 07:48:53 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-01.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-01 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-01
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-01/tmpkqqhddwx/pyc-base-uy3vdajs
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
fs01 KILLED | 56 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-01/tmpkqqhddwx/pyc-0-25gson8h
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d12]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs02 KILLED | 56 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-01/tmpkqqhddwx/pyc-1-p5se6qlx
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d12]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs03 KILLED | 54 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-01/tmpkqqhddwx/pyc-2-mq6ye136
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs04 KILLED | 56 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-01/tmpkqqhddwx/pyc-3-i63lm5bg
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d12]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d13]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d14]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fixture_scope/test@+2.1:negate | fs01 | `dec if isinstance(...)` -> `if not isinstance(...)` | KILLED 56 of 89 | d1: yes | 56 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/test@+3.1:negate | fs02 | `if call` -> `if not call` | KILLED 56 of 89 | d1: yes | 56 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/test@+4.1:negate | fs03 | `if isinstance(f, ast.Attribute)` -> `if not ...` | KILLED 54 of 89 | d1: yes | 54 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/cmp@+5.1:eq | fs04 | `!=` -> `==` | KILLED 56 of 89 | d1: yes | 56 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |

Chunk 02 (07:49:01 to 07:49:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-02.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-02 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-02
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-02/tmpdathp7jt/pyc-base-aswtu6hn
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
fs05 KILLED | 50 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-02/tmpdathp7jt/pyc-0-ikk78fjp
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d1]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs06 KILLED | 8 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-02/tmpdathp7jt/pyc-1-1h09gmfp
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d7]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs07 KILLED | 7 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-02/tmpdathp7jt/pyc-2-tl23ny1w
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs08 KILLED | 45 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-02/tmpdathp7jt/pyc-3-dnmzi6at
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fixture_scope/cmp@+7.1:is-not | fs05 | `is None` -> `is not None` | KILLED 50 of 89 | d1: yes | 50 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/test@+9.1:negate | fs06 | `if call.args` -> `if not call.args` | KILLED 8 of 89 | d3: yes | 8 ids, first test_fixture_scope_table[d3], test_fixture_scope_table[d5] (whole list in the fence) |
| _fixture_scope/cmp@+12.1:is-not | fs07 | `is None` -> `is not None` | KILLED 7 of 89 | d9: yes | 7 ids, first test_fixture_scope_table[d5], test_fixture_scope_table[d8] (whole list in the fence) |
| _fixture_scope/cmp@+14.1:ne | fs08 | `==` -> `!=` | KILLED 45 of 89 | d9: yes | 45 ids, first test_fixture_scope_table[d11], test_fixture_scope_table[d15] (whole list in the fence) |

Chunk 03 (07:49:31 to 07:49:56 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-03.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-03 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-03
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-03/tmplvkzo3nd/pyc-base-1xn55lea
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
fs09 KILLED | 44 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-03/tmplvkzo3nd/pyc-0-vvpjz7kl
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs10 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-03/tmplvkzo3nd/pyc-1-9ez0xmob
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs11 KILLED | 42 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-03/tmplvkzo3nd/pyc-2-xlgw9k13
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
fs12 KILLED | 44 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-03/tmplvkzo3nd/pyc-3-orcy8hyi
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d10]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d11]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d4]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d5]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fixture_scope/and@+15.1:swap | fs09 | `and` -> `or` | KILLED 44 of 89 | d6 d11: yes | 44 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/opnd@+15.1:drop | fs10 | drop `isinstance(kw.value, ast.Constant)` | KILLED 2 of 89 | d6: yes | test_fixture_scope_table[d6], test_wider_spawn_check_flags_synthetic[s3] |
| _fixture_scope/opnd@+15.2:drop | fs11 | drop `kw.value.value == "function"` | KILLED 42 of 89 | d4: yes | 42 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |
| _fixture_scope/cmp@+15.1:ne | fs12 | `==` -> `!=` | KILLED 44 of 89 | d5: yes | 44 ids, first test_fixture_scope_table[d10], test_fixture_scope_table[d11] (whole list in the fence) |

Chunk 04 (07:49:56 to 07:50:19 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-04.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-04 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-04
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-04/tmpmfjbsgo2/pyc-base-ctqo5n_y
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ce01 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-04/tmpmfjbsgo2/pyc-0-sdbdmv05
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ce02 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-04/tmpmfjbsgo2/pyc-1-0scu0r32
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ce03 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-04/tmpmfjbsgo2/pyc-2-vbt_s4dn
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ce04 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-04/tmpmfjbsgo2/pyc-3-psc3__1e
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _child_env_call/and@+2.1:swap | ce01 | both `and` -> `or` | KILLED 3 of 89 | s9: yes | test_wider_spawn_check_flags_synthetic[s11], test_wider_spawn_check_flags_synthetic[s12], test_wider_spawn_check_flags_synthetic[s9] |
| _child_env_call/opnd@+2.1:drop | ce02 | drop `isinstance(node, ast.Call)` | KILLED 1 of 89 | s9: yes | test_wider_spawn_check_flags_synthetic[s9] |
| _child_env_call/opnd@+2.2:drop | ce03 | drop `isinstance(node.func, ast.Name)` | KILLED 1 of 89 | s12: yes | test_wider_spawn_check_flags_synthetic[s12] |
| _child_env_call/opnd@+2.3:drop | ce04 | drop `node.func.id == "child_env"` | KILLED 1 of 89 | s11: yes | test_wider_spawn_check_flags_synthetic[s11] |

Chunk 05 (07:50:19 to 07:50:45 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-05.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-05 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-05
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-05/tmpgu02injo/pyc-base-p1moxfio
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ce05 KILLED | 25 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-05/tmpgu02injo/pyc-0-hc333soz
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
is01 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-05/tmpgu02injo/pyc-1-nx0jtwox
    FAILED tests.test_stale_bytecode::test_isolating_table[i15]
    FAILED tests.test_stale_bytecode::test_isolating_table[i16]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
is02 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-05/tmpgu02injo/pyc-2-kqwp9vb4
    FAILED tests.test_stale_bytecode::test_isolating_table[i16]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
is03 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-05/tmpgu02injo/pyc-3-zdl_82jb
    FAILED tests.test_stale_bytecode::test_isolating_table[i15]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _child_env_call/cmp@+2.1:ne | ce05 | `==` -> `!=` | KILLED 25 of 89 | s2: yes | 25 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s11] (whole list in the fence) |
| _isolating/and@+2.1:swap | is01 | `and` -> `or` | KILLED 2 of 89 | i15: yes | test_isolating_table[i15], test_isolating_table[i16] |
| _isolating/opnd@+2.1:drop | is02 | drop `isinstance(node, ast.Constant)` | KILLED 1 of 89 | i16: yes | test_isolating_table[i16] |
| _isolating/opnd@+2.2:drop | is03 | drop `isinstance(node.value, str)` | KILLED 1 of 89 | i15: yes | test_isolating_table[i15] |

Chunk 06 (07:50:45 to 07:51:09 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-06.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-06 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-06
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-06/tmpqiudrsm5/pyc-base-s4sxqjcp
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
is04 KILLED | 11 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-06/tmpqiudrsm5/pyc-0-ak_7cv6r
    FAILED tests.test_stale_bytecode::test_isolating_table[i10]
    FAILED tests.test_stale_bytecode::test_isolating_table[i11]
    FAILED tests.test_stale_bytecode::test_isolating_table[i12]
    FAILED tests.test_stale_bytecode::test_isolating_table[i13]
    FAILED tests.test_stale_bytecode::test_isolating_table[i6]
    FAILED tests.test_stale_bytecode::test_isolating_table[i7]
    FAILED tests.test_stale_bytecode::test_isolating_table[i8]
    FAILED tests.test_stale_bytecode::test_isolating_table[i9]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
is05 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-06/tmpqiudrsm5/pyc-1-6r10tamv
    FAILED tests.test_stale_bytecode::test_isolating_table[i11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
is06 KILLED | 12 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-06/tmpqiudrsm5/pyc-2-hwydnqxd
    FAILED tests.test_stale_bytecode::test_isolating_table[i11]
    FAILED tests.test_stale_bytecode::test_isolating_table[i1]
    FAILED tests.test_stale_bytecode::test_isolating_table[i2]
    FAILED tests.test_stale_bytecode::test_isolating_table[i3]
    FAILED tests.test_stale_bytecode::test_isolating_table[i4]
    FAILED tests.test_stale_bytecode::test_isolating_table[i5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
is07 KILLED | 10 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-06/tmpqiudrsm5/pyc-3-ypdeau07
    FAILED tests.test_stale_bytecode::test_isolating_table[i10]
    FAILED tests.test_stale_bytecode::test_isolating_table[i12]
    FAILED tests.test_stale_bytecode::test_isolating_table[i13]
    FAILED tests.test_stale_bytecode::test_isolating_table[i6]
    FAILED tests.test_stale_bytecode::test_isolating_table[i7]
    FAILED tests.test_stale_bytecode::test_isolating_table[i8]
    FAILED tests.test_stale_bytecode::test_isolating_table[i9]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _isolating/and@+3.1:swap | is04 | `and` -> `or` | KILLED 11 of 89 | i10 i11: yes | 11 ids, first test_isolating_table[i10], test_isolating_table[i11] (whole list in the fence) |
| _isolating/opnd@+3.1:drop | is05 | drop `s[:1] == "-"` | KILLED 2 of 89 | i11: yes | test_isolating_table[i11], test_wider_spawn_check_flags_synthetic[s2] |
| _isolating/cmp@+3.1:ne | is06 | `==` -> `!=` | KILLED 12 of 89 | i1: yes | 12 ids, first test_isolating_table[i11], test_isolating_table[i1] (whole list in the fence) |
| _isolating/opnd@+3.2:drop | is07 | drop `bool(ISOLATE & ...)` | KILLED 10 of 89 | i10: yes | 10 ids, first test_isolating_table[i10], test_isolating_table[i12] (whole list in the fence) |

Chunk 07 (07:51:15 to 07:51:40 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-07.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-07 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-07
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-07/tmpfpnm4ffv/pyc-base-7mjnaahp
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ar01 KILLED | 8 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-07/tmpfpnm4ffv/pyc-0-aueruizg
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar02 KILLED | 4 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-07/tmpfpnm4ffv/pyc-1-g1wxmx72
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar03 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-07/tmpfpnm4ffv/pyc-2-ljnm1283
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar04 KILLED | 7 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-07/tmpfpnm4ffv/pyc-3-c7d4g48l
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _argv/cmp@+2.1:ne | ar01 | `kw.arg == "args"` -> `!=` | KILLED 8 of 89 | s2 s20: yes | 8 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _argv/or@+3.1:swap | ar02 | both `or` -> `and` | KILLED 4 of 89 | s21 s32: yes | test_wider_spawn_check_flags_synthetic[s21], test_wider_spawn_check_flags_synthetic[s28], test_wider_spawn_check_flags_synthetic[s31], test_wider_spawn_check_flags_synthetic[s32] |
| _argv/opnd@+3.1:drop | ar03 | drop `name == "create_subprocess_exec"` | KILLED 1 of 89 | s31: yes | test_wider_spawn_check_flags_synthetic[s31] |
| _argv/cmp@+3.1:ne | ar04 | `==` -> `!=` | KILLED 7 of 89 | s2: yes | 7 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s20] (whole list in the fence) |

Chunk 08 (07:51:40 to 07:52:03 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-08.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-08 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-08
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-08/tmpcxnu4ihd/pyc-base-atbu84ns
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ar05 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-08/tmpcxnu4ihd/pyc-0-q2ddzvbu
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar06 KILLED | 8 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-08/tmpcxnu4ihd/pyc-1-hnpopckd
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar07 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-08/tmpcxnu4ihd/pyc-2-9pjtkn0y
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar08 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-08/tmpcxnu4ihd/pyc-3-21a7pm4n
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _argv/opnd@+3.2:drop | ar05 | drop `len(parts) != 1` | KILLED 2 of 89 | s32: yes | test_wider_spawn_check_flags_synthetic[s28], test_wider_spawn_check_flags_synthetic[s32] |
| _argv/cmp@+3.2:eq | ar06 | `!= 1` -> `== 1` | KILLED 8 of 89 | s2: yes | 8 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s20] (whole list in the fence) |
| _argv/cmp@+3.2:lt | ar07 | `!= 1` -> `< 1` | KILLED 1 of 89 | s32: yes | test_wider_spawn_check_flags_synthetic[s32] |
| _argv/cmp@+3.2:gt | ar08 | `!= 1` -> `> 1` | KILLED 1 of 89 | s28: yes | test_wider_spawn_check_flags_synthetic[s28] |

Chunk 09 (07:52:03 to 07:52:29 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-09.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-09 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-09
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-09/tmpvd4d5tm5/pyc-base-muk0ce5q
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ar09 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-09/tmpvd4d5tm5/pyc-0-iiq5qn3b
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ar10 KILLED | 7 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-09/tmpvd4d5tm5/pyc-1-842js8_x
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
se01 KILLED | 7 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-09/tmpvd4d5tm5/pyc-2-_cxs9cjv
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
se02 KILLED | 5 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-09/tmpvd4d5tm5/pyc-3-ud_6nqc2
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _argv/opnd@+3.3:drop | ar09 | drop `not isinstance(parts[0], ...)` | KILLED 1 of 89 | s21: yes | test_wider_spawn_check_flags_synthetic[s21] |
| _argv/not@+3.1:drop | ar10 | `not isinstance(...)` -> `isinstance(...)` | KILLED 7 of 89 | s2: yes | 7 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s20] (whole list in the fence) |
| _sys_executable/and@+2.1:swap | se01 | both `and` -> `or` | KILLED 7 of 89 | s29 s24: yes | 7 ids, first test_wider_spawn_check_flags_synthetic[s21], test_wider_spawn_check_flags_synthetic[s23] (whole list in the fence) |
| _sys_executable/opnd@+2.1:drop | se02 | drop `isinstance(node, ast.Attribute)` | KILLED 5 of 89 | s23 s29: yes | 5 ids, first test_wider_spawn_check_flags_synthetic[s21], test_wider_spawn_check_flags_synthetic[s23] (whole list in the fence) |

Chunk 10 (07:52:29 to 07:52:55 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-10.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-10 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-10
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-10/tmpcv79os8i/pyc-base-2xf7w9l2
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
se03 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-10/tmpcv79os8i/pyc-0-e7r746ru
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
se04 KILLED | 9 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-10/tmpcv79os8i/pyc-1-dmqn5y8j
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
se05 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-10/tmpcv79os8i/pyc-2-fgmkhki8
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
se06 KILLED | 9 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-10/tmpcv79os8i/pyc-3-1o67rq1r
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _sys_executable/opnd@+2.2:drop | se03 | drop `node.attr == "executable"` | KILLED 1 of 89 | s24: yes | test_wider_spawn_check_flags_synthetic[s24] |
| _sys_executable/cmp@+2.1:ne | se04 | `==` -> `!=` (attr) | KILLED 9 of 89 | s2: yes | 9 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _sys_executable/opnd@+2.3:drop | se05 | drop `getattr(node.value, "id", None) == "sys"` | KILLED 1 of 89 | s25: yes | test_wider_spawn_check_flags_synthetic[s25] |
| _sys_executable/cmp@+2.2:ne | se06 | `==` -> `!=` (id) | KILLED 9 of 89 | s2: yes | 9 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |

Chunk 11 (07:52:55 to 07:53:21 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-11.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-11 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-11
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-11/tmps3cnaou2/pyc-base-zu6slomt
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sa01 KILLED | 44 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-11/tmps3cnaou2/pyc-0-rpfv3imk
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sa02 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-11/tmps3cnaou2/pyc-1-ryhuw7km
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sa03 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-11/tmps3cnaou2/pyc-2-xhgn_t6v
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sa04 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-11/tmps3cnaou2/pyc-3-bk8b86en
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_aliases/test@+3.1:negate | sa01 | `if isinstance(n, ast.ImportFrom)` -> `if not ...` | KILLED 44 of 89 | s1: yes | 44 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _spawn_aliases/and@+4.1:swap | sa02 | `and` -> `or` | KILLED 2 of 89 | s41: yes | test_wider_spawn_check_flags_synthetic[s41], test_wider_spawn_check_flags_synthetic[s42] |
| _spawn_aliases/opnd@+4.1:drop | sa03 | drop `a.asname` | KILLED 1 of 89 | s42: yes | test_wider_spawn_check_flags_synthetic[s42] |
| _spawn_aliases/opnd@+4.2:drop | sa04 | drop `a.name in names` | KILLED 1 of 89 | s41: yes | test_wider_spawn_check_flags_synthetic[s41] |

Chunk 12 (07:53:33 to 07:53:58 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-12.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-12 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-12
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-12/tmpd64929fb/pyc-base-l6ya_5b6
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sa05 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-12/tmpd64929fb/pyc-0-qdbobla4
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp01 KILLED | 41 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-12/tmpd64929fb/pyc-1-_z9zw60t
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp02 KILLED | 41 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-12/tmpd64929fb/pyc-2-dn6v0278
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp03 KILLED | 41 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-12/tmpd64929fb/pyc-3-q_lk7ge1
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_aliases/cmp@+4.1:not-in | sa05 | `in` -> `not in` | KILLED 3 of 89 | s40: yes | test_wider_spawn_check_flags_synthetic[s40], test_wider_spawn_check_flags_synthetic[s41], test_wider_spawn_check_flags_synthetic[s43] |
| _spawn_problem/test@+3.1:negate | sp01 | `if isinstance(f, ast.Attribute)` -> `if not ...` | KILLED 41 of 89 | s1: yes | 41 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _spawn_problem/cmp@+5.1:not-in | sp02 | `in` -> `not in` | KILLED 41 of 89 | s1 s2: yes | 41 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _spawn_problem/cmp@+7.1:in | sp03 | `not in` -> `in` | KILLED 41 of 89 | s1: yes | 41 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |

Chunk 13 (07:53:58 to 07:54:23 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-13.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-13 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-13
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-13/tmpezzfulw2/pyc-base-ohhn0am3
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp04 KILLED | 24 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-13/tmpezzfulw2/pyc-0-t19_mq4l
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp05 KILLED | 12 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-13/tmpezzfulw2/pyc-1-4_t4198v
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp06 KILLED | 9 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-13/tmpezzfulw2/pyc-2-wr5gybco
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp07 KILLED | 33 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-13/tmpezzfulw2/pyc-3-rgw9ja19
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/cmp@+9.1:ne | sp04 | `==` -> `!=` | KILLED 24 of 89 | s2: yes | 24 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/or@+10.1:swap | sp05 | `or` -> `and` | KILLED 12 of 89 | s1: yes | 12 ids, first test_wider_spawn_check_flags_synthetic[s11], test_wider_spawn_check_flags_synthetic[s12] (whole list in the fence) |
| _spawn_problem/opnd@+10.1:drop | sp06 | drop `not env` | KILLED 9 of 89 | s1: yes | 9 ids, first test_wider_spawn_check_flags_synthetic[s15], test_wider_spawn_check_flags_synthetic[s16] (whole list in the fence) |
| _spawn_problem/not@+10.1:drop | sp07 | `not env` -> `env` | KILLED 33 of 89 | s2: yes | 33 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |

Chunk 14 (07:54:23 to 07:54:48 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-14.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-14 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-14
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-14/tmp8ux8d57e/pyc-base-vb04jn5n
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp08 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-14/tmp8ux8d57e/pyc-0-yfb4cyaf
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp09 KILLED | 27 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-14/tmp8ux8d57e/pyc-1-4rsw3492
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp10 KILLED | 5 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-14/tmp8ux8d57e/pyc-2-w8tawvla
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp11 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-14/tmp8ux8d57e/pyc-3-3agjhh5l
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/opnd@+10.2:drop | sp08 | drop `not _child_env_call(env[0])` | KILLED 3 of 89 | s9 s11 s12: yes | test_wider_spawn_check_flags_synthetic[s11], test_wider_spawn_check_flags_synthetic[s12], test_wider_spawn_check_flags_synthetic[s9] |
| _spawn_problem/not@+10.2:drop | sp09 | `not _child_env_call(...)` -> `_child_env_call(...)` | KILLED 27 of 89 | s2: yes | 27 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s11] (whole list in the fence) |
| _spawn_problem/or@+12.1:swap | sp10 | outer `or` -> `and` | KILLED 5 of 89 | s30 s34: yes | 5 ids, first test_wider_spawn_check_flags_synthetic[s22], test_wider_spawn_check_flags_synthetic[s30] (whole list in the fence) |
| _spawn_problem/opnd@+12.1:drop | sp11 | drop `name == "create_subprocess_shell"` | KILLED 1 of 89 | s34: yes | test_wider_spawn_check_flags_synthetic[s34] |

Chunk 15 (07:54:48 to 07:55:13 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-15.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-15 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-15
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-15/tmp5gvsu4e2/pyc-base-jy__h9_z
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp12 KILLED | 20 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-15/tmp5gvsu4e2/pyc-0-wqnogb4u
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp13 KILLED | 4 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-15/tmp5gvsu4e2/pyc-1-5x3eil7b
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp14 KILLED | 4 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-15/tmp5gvsu4e2/pyc-2-jzklt0vw
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp15 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-15/tmp5gvsu4e2/pyc-3-pydrv3i_
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/cmp@+12.1:ne | sp12 | `==` -> `!=` | KILLED 20 of 89 | s2: yes | 20 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/opnd@+12.2:drop | sp13 | drop `any(...)` | KILLED 4 of 89 | s30 s35: yes | test_wider_spawn_check_flags_synthetic[s22], test_wider_spawn_check_flags_synthetic[s30], test_wider_spawn_check_flags_synthetic[s35], test_wider_spawn_check_flags_synthetic[s36] |
| _spawn_problem/or@+12.2:swap | sp14 | inner `or` -> `and` | KILLED 4 of 89 | s30: yes | test_wider_spawn_check_flags_synthetic[s22], test_wider_spawn_check_flags_synthetic[s30], test_wider_spawn_check_flags_synthetic[s35], test_wider_spawn_check_flags_synthetic[s36] |
| _spawn_problem/opnd@+12.3:drop | sp15 | drop `kw.arg is None` | KILLED 1 of 89 | s22: yes | test_wider_spawn_check_flags_synthetic[s22] |

Chunk 16 (07:55:13 to 07:55:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-16.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-16 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-16
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-16/tmp4i5dlwig/pyc-base-dpscwjlf
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp16 KILLED | 19 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-16/tmp4i5dlwig/pyc-0-g6uuzbi6
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp17 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-16/tmp4i5dlwig/pyc-1-ux5arut1
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp18 KILLED | 19 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-16/tmp4i5dlwig/pyc-2-iyu29d27
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp19 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-16/tmp4i5dlwig/pyc-3-7vymtcn_
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/cmp@+12.2:is-not | sp16 | `is None` -> `is not None` | KILLED 19 of 89 | s2: yes | 19 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/opnd@+12.4:drop | sp17 | drop `kw.arg in SHELL_KEYS` | KILLED 3 of 89 | s30 s35: yes | test_wider_spawn_check_flags_synthetic[s30], test_wider_spawn_check_flags_synthetic[s35], test_wider_spawn_check_flags_synthetic[s36] |
| _spawn_problem/cmp@+12.3:not-in | sp18 | `in` -> `not in` | KILLED 19 of 89 | s2: yes | 19 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/and@+15.1:swap | sp19 | `and` -> `or` | KILLED 3 of 89 | s27 s26: yes | test_wider_spawn_check_flags_synthetic[s26], test_wider_spawn_check_flags_synthetic[s27], test_wider_spawn_check_flags_synthetic[s32] |

Chunk 17 (07:55:35 to 07:55:58 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-17.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-17 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-17
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-17/tmpe_1gkrfm/pyc-base-zj60vm01
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp20 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-17/tmpe_1gkrfm/pyc-0-t6jis3lf
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp21 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-17/tmpe_1gkrfm/pyc-1-esskvvxl
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp22 KILLED | 11 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-17/tmpe_1gkrfm/pyc-2-cizgos9y
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp23 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-17/tmpe_1gkrfm/pyc-3-lzlr81aq
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/opnd@+15.1:drop | sp20 | drop `isinstance(n, ast.Constant)` | KILLED 2 of 89 | s26: yes | test_wider_spawn_check_flags_synthetic[s26], test_wider_spawn_check_flags_synthetic[s32] |
| _spawn_problem/opnd@+15.2:drop | sp21 | drop `isinstance(n.value, str)` | KILLED 1 of 89 | s27: yes | test_wider_spawn_check_flags_synthetic[s27] |
| _spawn_problem/or@+16.1:swap | sp22 | both `or` -> `and` | KILLED 11 of 89 | s29 s28: yes | 11 ids, first test_wider_spawn_check_flags_synthetic[s21], test_wider_spawn_check_flags_synthetic[s23] (whole list in the fence) |
| _spawn_problem/opnd@+16.1:drop | sp23 | drop `not argv` | KILLED 1 of 89 | s28: yes | test_wider_spawn_check_flags_synthetic[s28] |

Chunk 18 (07:55:58 to 07:56:21 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-18.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-18 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-18
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-18/tmpe8djg4t1/pyc-base-115ke46i
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp24 KILLED | 9 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-18/tmpe8djg4t1/pyc-0-_jlvaybw
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp25 KILLED | 6 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-18/tmpe8djg4t1/pyc-1-96sgbxqs
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp26 KILLED | 14 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-18/tmpe8djg4t1/pyc-2-dywhkhbi
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp27 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-18/tmpe8djg4t1/pyc-3-pna_69x5
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/not@+16.1:drop | sp24 | `not argv` -> `argv` | KILLED 9 of 89 | s2: yes | 9 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/opnd@+16.2:drop | sp25 | drop `not _sys_executable(argv[0])` | KILLED 6 of 89 | s29: yes | 6 ids, first test_wider_spawn_check_flags_synthetic[s21], test_wider_spawn_check_flags_synthetic[s23] (whole list in the fence) |
| _spawn_problem/not@+16.2:drop | sp26 | `not _sys_executable(...)` -> `_sys_executable(...)` | KILLED 14 of 89 | s2: yes | 14 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/opnd@+16.3:drop | sp27 | drop `not rest` | KILLED 3 of 89 | s27 s26: yes | test_wider_spawn_check_flags_synthetic[s26], test_wider_spawn_check_flags_synthetic[s27], test_wider_spawn_check_flags_synthetic[s37] |

Chunk 19 (07:56:21 to 07:56:44 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-19.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-19 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-19
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-19/tmpwqxnor3g/pyc-base-e363iupi
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
sp28 KILLED | 11 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-19/tmpwqxnor3g/pyc-0-_8hnyiw_
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
sp29 KILLED | 8 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-19/tmpwqxnor3g/pyc-1-sk3nif8z
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ws01 KILLED | 44 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-19/tmpwqxnor3g/pyc-2-73vjg6pi
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ws02 KILLED | 44 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-19/tmpwqxnor3g/pyc-3-tvpjamfu
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s17]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _spawn_problem/not@+16.3:drop | sp28 | `not rest` -> `rest` | KILLED 11 of 89 | s2: yes | 11 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _spawn_problem/test@+18.1:negate | sp29 | `if any(...)` -> `if not any(...)` | KILLED 8 of 89 | s2 s5: yes | 8 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| _wider_spawns/not@+6.1:drop | ws01 | `if not isinstance` -> `if isinstance` | KILLED 44 of 89 | s1 T10: yes | 44 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _wider_spawns/cmp@+8.1:in | ws02 | `not in` -> `in` | KILLED 44 of 89 | s1 s6 T10: yes | 44 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |

Chunk 20 (07:56:44 to 07:57:09 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-20.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-20 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-20
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-20/tmp2eqxtagr/pyc-base-eyw1b63t
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ws03 KILLED | 41 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-20/tmp2eqxtagr/pyc-0-koe42ztc
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ws04 KILLED | 41 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-20/tmp2eqxtagr/pyc-1-r6m9l2cy
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M2 KILLED | 41 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-20/tmp2eqxtagr/pyc-2-errkvscr
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s42]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M4 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-20/tmp2eqxtagr/pyc-3-lqh8wb_v
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d6]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _wider_spawns/test@+12.1:negate | ws03 | `if isinstance(sub, ...)` -> `if not ...` | KILLED 41 of 89 | s1: yes | 41 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| _wider_spawns/test@+13.1:negate | ws04 | `if why:` -> `if not why:` | KILLED 41 of 89 | s2: yes | 41 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| M2 | M2 | `if "wider" not in [...]:` -> `if True:` | KILLED 41 of 89 | s1: yes | 41 ids, first test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s10] (whole list in the fence) |
| M4 | M4 | non-literal scope read as function | KILLED 2 of 89 | d6 s3: yes | test_fixture_scope_table[d6], test_wider_spawn_check_flags_synthetic[s3] |

Chunk 21 (07:57:09 to 07:57:32 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-21.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-21 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-21
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-21/tmpb2f17j0h/pyc-base-_7o37jtd
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
M5 KILLED | 4 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-21/tmpb2f17j0h/pyc-0-91c9zvxr
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d3]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d9]
    FAILED tests.test_stale_bytecode::test_wider_fixtures_use_child_env
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s4]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M6 KILLED | 5 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-21/tmpb2f17j0h/pyc-1-gztz40ba
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M7 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-21/tmpb2f17j0h/pyc-2-xpwuyebv
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M8 KILLED | 4 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-21/tmpb2f17j0h/pyc-3-fatphqg4
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M5 | M5 | `_fixture_scope` last `return "function"` -> `"wider"` | KILLED 4 of 89 | d9 s4: yes | test_fixture_scope_table[d3], test_fixture_scope_table[d9], test_wider_fixtures_use_child_env, test_wider_spawn_check_flags_synthetic[s4] |
| M6 | M6 | `if any(_isolating(n) for n in argv):` -> `if False:` | KILLED 5 of 89 | s5 s10 s13 s20 s33: yes | 5 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| M7 | M7 | `if name in ALWAYS_SPAWNS:` -> `if False:` | KILLED 3 of 89 | s7 s14 s43: yes | test_wider_spawn_check_flags_synthetic[s14], test_wider_spawn_check_flags_synthetic[s43], test_wider_spawn_check_flags_synthetic[s7] |
| M8 | M8 | `getattr(f, "id", None)` -> `None` in `_spawn_problem` | KILLED 4 of 89 | s8: yes | test_wider_spawn_check_flags_synthetic[s40], test_wider_spawn_check_flags_synthetic[s41], test_wider_spawn_check_flags_synthetic[s43], test_wider_spawn_check_flags_synthetic[s8] |

Chunk 22 (07:57:32 to 07:57:56 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-22.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-22 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-22
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-22/tmp9dewxflz/pyc-base-ej31owdb
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
M8b KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-22/tmp9dewxflz/pyc-0-opwijyv6
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d15]
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M8c KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-22/tmp9dewxflz/pyc-1-lh9hl8q6
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M8d KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-22/tmp9dewxflz/pyc-2-lckffh20
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M10 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-22/tmp9dewxflz/pyc-3-f081o24z
    FAILED tests.test_stale_bytecode::test_child_env_helper
RESTORED tests/conftest.py sha256 c33c7fbfa499
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M8b | M8b | `getattr(f, "id", None)` -> `None` in `_fixture_scope` | KILLED 3 of 89 | d2: yes | test_fixture_scope_table[d15], test_fixture_scope_table[d2], test_wider_spawn_check_flags_synthetic[s8] |
| M8c | M8c | `getattr(node.value, "id", None)` -> `node.value.id` | KILLED 1 of 89 | s25: yes | test_wider_spawn_check_flags_synthetic[s25] |
| M8d | M8d | `name = renamed.get(name, name)` -> `name = name` | KILLED 2 of 89 | s40: yes | test_wider_spawn_check_flags_synthetic[s40], test_wider_spawn_check_flags_synthetic[s43] |
| M10 | M10 | child_env without the PYTHONDONTWRITEBYTECODE key | KILLED 1 of 89 | T6: yes | test_child_env_helper |

Chunk 23 (07:58:03 to 07:58:27 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-23.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-23 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-23
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-23/tmpp5byh6d5/pyc-base-lapf2olk
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
M11 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-23/tmpp5byh6d5/pyc-0-nxs0vmlh
    FAILED tests.test_stale_bytecode::test_child_env_helper
RESTORED tests/conftest.py sha256 c33c7fbfa499
hs1 KILLED | 10 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-23/tmpp5byh6d5/pyc-1-ihh8ske1
    FAILED tests.test_stale_bytecode::test_isolating_table[i1]
    FAILED tests.test_stale_bytecode::test_isolating_table[i2]
    FAILED tests.test_stale_bytecode::test_isolating_table[i3]
    FAILED tests.test_stale_bytecode::test_isolating_table[i4]
    FAILED tests.test_stale_bytecode::test_isolating_table[i5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hs2 KILLED | 10 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-23/tmpp5byh6d5/pyc-2-45ggwvdx
    FAILED tests.test_stale_bytecode::test_isolating_table[i1]
    FAILED tests.test_stale_bytecode::test_isolating_table[i2]
    FAILED tests.test_stale_bytecode::test_isolating_table[i3]
    FAILED tests.test_stale_bytecode::test_isolating_table[i4]
    FAILED tests.test_stale_bytecode::test_isolating_table[i5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hi1 KILLED | 10 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-23/tmpp5byh6d5/pyc-3-u0yx_w1g
    FAILED tests.test_stale_bytecode::test_isolating_table[i1]
    FAILED tests.test_stale_bytecode::test_isolating_table[i2]
    FAILED tests.test_stale_bytecode::test_isolating_table[i3]
    FAILED tests.test_stale_bytecode::test_isolating_table[i4]
    FAILED tests.test_stale_bytecode::test_isolating_table[i5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M11 | M11 | child_env order back to 03's (guard before extra) | KILLED 1 of 89 | T6: yes | test_child_env_helper |
| hs1 | hs1 | `s[:1] == "-"` -> `s == "-"` | KILLED 10 of 89 | i1: yes | 10 ids, first test_isolating_table[i1], test_isolating_table[i2] (whole list in the fence) |
| hs2 | hs2 | `s[1:])))` -> `s)))` | KILLED 10 of 89 | i1: yes | 10 ids, first test_isolating_table[i1], test_isolating_table[i2] (whole list in the fence) |
| hi1 | hi1 | `s[:1]` -> `s[:2]` | KILLED 10 of 89 | i1: yes | 10 ids, first test_isolating_table[i1], test_isolating_table[i2] (whole list in the fence) |

Chunk 24 (07:58:28 to 07:58:51 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-24.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-24 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-24
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-24/tmpostrwqro/pyc-base-gtg8dzs7
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
hi2 KILLED | 14 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-24/tmpostrwqro/pyc-0-c_ei71y8
    FAILED tests.test_stale_bytecode::test_isolating_table[i1]
    FAILED tests.test_stale_bytecode::test_isolating_table[i2]
    FAILED tests.test_stale_bytecode::test_isolating_table[i3]
    FAILED tests.test_stale_bytecode::test_isolating_table[i5]
    FAILED tests.test_stale_bytecode::test_isolating_table[i6]
    FAILED tests.test_stale_bytecode::test_isolating_table[i7]
    FAILED tests.test_stale_bytecode::test_isolating_table[i8]
    FAILED tests.test_stale_bytecode::test_isolating_table[i9]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hi3 KILLED | 8 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-24/tmpostrwqro/pyc-1-99zxyvsw
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hi4 KILLED | 10 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-24/tmpostrwqro/pyc-2-f7euonpu
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hi5 KILLED | 7 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-24/tmpostrwqro/pyc-3-kxmhy1b4
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| hi2 | hi2 | `s[1:]` -> `s[2:]` | KILLED 14 of 89 | i1: yes | 14 ids, first test_isolating_table[i1], test_isolating_table[i2] (whole list in the fence) |
| hi3 | hi3 | `argv[1:]` -> `argv[0:]` | KILLED 8 of 89 | s2: yes | 8 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| hi4 | hi4 | `_sys_executable(argv[0])` -> `(argv[1])` | KILLED 10 of 89 | s2: yes | 10 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s13] (whole list in the fence) |
| hi5 | hi5 | `len(parts) != 1` -> `!= 2` | KILLED 7 of 89 | s2: yes | 7 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s20] (whole list in the fence) |

Chunk 25 (07:58:51 to 07:59:16 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-25.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-25 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-25
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-25/tmpekkdtlxv/pyc-base-l77gxi1g
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
hi6 KILLED | 14 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-25/tmpekkdtlxv/pyc-0-7mgnjw1c
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hi7 KILLED | 13 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-25/tmpekkdtlxv/pyc-1-nmv8xuea
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hb1 KILLED | 10 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-25/tmpekkdtlxv/pyc-2-5p69ejr0
    FAILED tests.test_stale_bytecode::test_isolating_table[i10]
    FAILED tests.test_stale_bytecode::test_isolating_table[i12]
    FAILED tests.test_stale_bytecode::test_isolating_table[i13]
    FAILED tests.test_stale_bytecode::test_isolating_table[i6]
    FAILED tests.test_stale_bytecode::test_isolating_table[i7]
    FAILED tests.test_stale_bytecode::test_isolating_table[i8]
    FAILED tests.test_stale_bytecode::test_isolating_table[i9]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s39]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hb2 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-25/tmpekkdtlxv/pyc-3-fkraorvg
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| hi6 | hi6 | `isinstance(parts[0]` -> `isinstance(parts[1]` | KILLED 14 of 89 | s2: yes | 14 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s20] (whole list in the fence) |
| hi7 | hi7 | `parts[0].elts` -> `parts[1].elts` | KILLED 13 of 89 | s2: yes | 13 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s20] (whole list in the fence) |
| hb1 | hb1 | `ISOLATE & set(` -> `ISOLATE | set(` | KILLED 10 of 89 | i10: yes | 10 ids, first test_isolating_table[i10], test_isolating_table[i12] (whole list in the fence) |
| hb2 | hb2 | `ENV_SPAWNS + ALWAYS_SPAWNS` -> `ENV_SPAWNS` | KILLED 1 of 89 | s43: yes | test_wider_spawn_check_flags_synthetic[s43] |

Chunk 26 (07:59:16 to 07:59:42 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-26.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-26 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-26
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-26/tmp1jl1lm5b/pyc-base-kresyboq
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
ht1 KILLED | 7 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-26/tmp1jl1lm5b/pyc-0-65_65ioy
    FAILED tests.test_stale_bytecode::test_isolating_table[i12]
    FAILED tests.test_stale_bytecode::test_isolating_table[i6]
    FAILED tests.test_stale_bytecode::test_isolating_table[i7]
    FAILED tests.test_stale_bytecode::test_isolating_table[i8]
    FAILED tests.test_stale_bytecode::test_isolating_table[i9]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hp1 KILLED | 5 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-26/tmp1jl1lm5b/pyc-1-5p9_njvw
    FAILED tests.test_stale_bytecode::test_isolating_table[i6]
    FAILED tests.test_stale_bytecode::test_isolating_table[i7]
    FAILED tests.test_stale_bytecode::test_isolating_table[i8]
    FAILED tests.test_stale_bytecode::test_isolating_table[i9]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s38]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hp2 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-26/tmp1jl1lm5b/pyc-2-9kduwp7s
    FAILED tests.test_stale_bytecode::test_isolating_table[i4]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hw2 KILLED | 36 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-26/tmp1jl1lm5b/pyc-3-zst8keh_
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s10]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s13]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s14]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s16]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s19]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s1]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s20]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s21]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s22]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s23]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s24]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s25]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s28]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s29]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s31]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s32]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s34]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s37]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s3]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s41]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s5]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s7]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| ht1 | ht1 | `itertools.takewhile` -> `filter` | KILLED 7 of 89 | i6 i12: yes | 7 ids, first test_isolating_table[i12], test_isolating_table[i6] (whole list in the fence) |
| hp1 | hp1 | `PY_FLAGS.__contains__` -> `str.isalpha` (I3 p3) | KILLED 5 of 89 | i6 i7 i8 i9 s38: yes | 5 ids, first test_isolating_table[i6], test_isolating_table[i7] (whole list in the fence) |
| hp2 | hp2 | `PY_FLAGS.__contains__` -> `ISOLATE.__contains__` | KILLED 1 of 89 | i4: yes | test_isolating_table[i4] |
| hw2 | hw2 | `ast.walk(node)` -> `node.body` | KILLED 36 of 89 | s1: yes | 36 ids, first test_wider_spawn_check_flags_synthetic[s10], test_wider_spawn_check_flags_synthetic[s11] (whole list in the fence) |

Chunk 27 (07:59:42 to 08:00:06 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-27.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-27 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-27
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-27/tmpc4jlwi7e/pyc-base-jxqkf77i
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
hw3 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-27/tmpc4jlwi7e/pyc-0-btdtpt48
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s40]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s43]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ha1 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-27/tmpc4jlwi7e/pyc-1-2br5uaw1
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s18]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ha2 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-27/tmpc4jlwi7e/pyc-2-qi_puup6
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s26]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s27]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ha3 KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-27/tmpc4jlwi7e/pyc-3-4s5ee1ko
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s33]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| hw3 | hw3 | `ast.walk(tree)` -> `tree.body` in `_spawn_aliases` | KILLED 2 of 89 | s40: yes | test_wider_spawn_check_flags_synthetic[s40], test_wider_spawn_check_flags_synthetic[s43] |
| ha1 | ha1 | `(ast.FunctionDef, ast.AsyncFunctionDef)` -> `ast.FunctionDef` | KILLED 1 of 89 | s18: yes | test_wider_spawn_check_flags_synthetic[s18] |
| ha2 | ha2 | `rest = all(` -> `rest = any(` | KILLED 2 of 89 | s27: yes | test_wider_spawn_check_flags_synthetic[s26], test_wider_spawn_check_flags_synthetic[s27] |
| ha3 | ha3 | `(ast.List, ast.Tuple)` -> `ast.List` | KILLED 1 of 89 | s33: yes | test_wider_spawn_check_flags_synthetic[s33] |

Chunk 28 (08:00:06 to 08:00:31 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-28.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-28 --timeout 300 --paths tests/test_stale_bytecode.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-28
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE scripts/mutants.py sha256 1d666af097d99c367f8b2192e9833e79903d6b55baf4205189cce6ba0ab4657d == 09546bc12e10:scripts/mutants.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 e920e02268bd41f178596bdaf97840cfe15c122b1f9bcf6abf160e8f5d856ad1 == 09546bc12e10:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-28/tmpf4s4f7ea/pyc-base-oqfzsh97
BASE exit 0 | 89 ids | 09546bc12e10 | 89 passed, 0 skipped
hk1 KILLED | 2 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-28/tmpf4s4f7ea/pyc-0-n9y0zw9p
    FAILED tests.test_stale_bytecode::test_spawn_tables
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s35]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
hk2 KILLED | 3 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-28/tmpf4s4f7ea/pyc-1-1n29b6n0
    FAILED tests.test_stale_bytecode::test_spawn_tables
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s30]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s36]
RESTORED tests/test_stale_bytecode.py sha256 e920e02268bd
M1 KILLED | 4 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-28/tmpf4s4f7ea/pyc-2-rl4gq1a9
    FAILED tests.test_stale_bytecode::test_mutants_help_writes_no_pyc[isolated]
    FAILED tests.test_stale_bytecode::test_mutants_help_writes_no_pyc[plain]
    FAILED tests.test_stale_bytecode::test_mutants_import_writes_no_pg_pyc
    FAILED tests.test_stale_bytecode::test_mutants_never_reads_stale_pg_pyc
RESTORED scripts/mutants.py sha256 1d666af097d9
M1c KILLED | 1 failed of 89 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-28/tmpf4s4f7ea/pyc-3-kxl9955b
    FAILED tests.test_stale_bytecode::test_mutants_import_writes_no_pg_pyc
RESTORED scripts/mutants.py sha256 1d666af097d9
ROWS 4
mutants exit 0
```

Mutant base: 89 ids at 09546bc12e10
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| hk1 | hk1 | `("shell", "executable")` -> `("shell",)` | KILLED 2 of 89 | s35: yes | test_spawn_tables, test_wider_spawn_check_flags_synthetic[s35] |
| hk2 | hk2 | `("shell", "executable")` -> `("executable",)` | KILLED 3 of 89 | s30 s36: yes | test_spawn_tables, test_wider_spawn_check_flags_synthetic[s30], test_wider_spawn_check_flags_synthetic[s36] |
| M1 | M1 | load back to `_spec.loader.exec_module(_pg)` | KILLED 4 of 89 | T1p T1i T2 T3: yes | test_mutants_help_writes_no_pyc[isolated], test_mutants_help_writes_no_pyc[plain], test_mutants_import_writes_no_pg_pyc, test_mutants_never_reads_stale_pg_pyc |
| M1c | M1c | `module_from_spec(_spec)` -> `type(sys)("probe_guardrails")` | KILLED 1 of 89 | T2: yes | test_mutants_import_writes_no_pg_pyc |

Chunk 29 (08:00:31 to 08:00:38 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/mutants.py --ref 09546bc --rows /tmp/scratch/i2-141-r2-nqml85h7/gen/chunk-29.json --scratch /tmp/scratch/i2-141-r2-nqml85h7/mut-29 --timeout 300 --paths tests/test_pipeline_check.py -k i_flag_rule`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-141-r2-nqml85h7/mut-29
REF 09546bc = 09546bc12e10bc4086f5eabd728550720edd90b3
FILE .claude/agents/a1-auditor.md sha256 9f453c2d878141b6fbd24fce5678da4a0e78a6c884bb6336b759640682f44728 == 09546bc12e10:.claude/agents/a1-auditor.md
FILE .claude/agents/i3-verifier.md sha256 369e22407b80c9ca07b5877eefeec99be594d7a34000908dc7e962971473a1c0 == 09546bc12e10:.claude/agents/i3-verifier.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 09546bc12e10:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == 09546bc12e10:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 6f5635defaf6d7bf0f7784883e80d156cc15d68637086708fa8cb59576562786 == 09546bc12e10:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k i_flag_rule
ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-29/tmpv6e78uk1/pyc-base-rvmslmo0
BASE exit 0 | 1 ids | 09546bc12e10 | 1 passed, 0 skipped
M9 KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-29/tmpv6e78uk1/pyc-0-ec_21lsz
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/a1-auditor.md sha256 9f453c2d8781
M9b KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i2-141-r2-nqml85h7/mut-29/tmpv6e78uk1/pyc-1-svppbeqj
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/i3-verifier.md sha256 369e22407b80
ROWS 2
mutants exit 0
```

Mutant base: 1 ids at 09546bc12e10
Mutant rows: 2

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M9 | M9 | I_FLAG_RULE deleted from a1-auditor.md | KILLED 1 of 1 | T11: yes | test_i_flag_rule_in_three_agents |
| M9b | M9b | `(item 107). Under` -> `(item 107).  Under` (adjacency broken) | KILLED 1 of 1 | T11: yes | test_i_flag_rule_in_three_agents |

Full suite (04 Runs 2), from the repo root at the build commit 09546bc (the checkout held no other change; 08:00:58 to 08:06:30 UTC), run alone. Command `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 -m pytest -q`; tail of the output:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1835 passed, 1 skipped in 331.30s (0:05:31)
```
Suite: 1 failed, 1835 passed, 1 skipped in 331.30s (0:05:31)

1835 passed = round 1's 1794 + 41 (T8 s20-s43: 24, T12 i1-i17: 17). The one failure is `test_repo_pipeline_has_no_skipped_items` (item 071, RI-018). Its failing lines (grep of the `E` lines) are `I3 FAIL: 122, 141` (122 parked by the person; 141 is this item, sent back by I3 round 1 and waiting for round 2's 06), `LOOP LIMIT: 122` (another item), `STUCK: 142, 143, 144, 145` (items opened 2026-11-30 with request.md only, not made by this round) and `INCOMPLETE: 141 (05 has no 'Suite:' line (item 082))` (05 at the build commit had round 1's `Suite:` line moved into a fence and this round's not yet written; the line above adds it). `UNTRACKED CHANGE: none`, `SKIPPED: none`. None is a defect of this build.

Compound checks, `--check` against this 05 (item 125; each must exit 0; rule h reads only this round 2 run section):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _fixture_scope --check work/141/05-build-report.md; echo "exit $?"
_fixture_scope/test@+2.1:negate isinstance(dec, ast.Call)
_fixture_scope/test@+3.1:negate call
_fixture_scope/test@+4.1:negate isinstance(f, ast.Attribute)
_fixture_scope/cmp@+5.1:eq name != "fixture"
_fixture_scope/cmp@+7.1:is-not call is None
_fixture_scope/test@+9.1:negate call.args
_fixture_scope/cmp@+12.1:is-not kw.arg is None
_fixture_scope/cmp@+14.1:ne kw.arg == "scope"
_fixture_scope/and@+15.1:swap isinstance(kw.value, ast.Constant) and kw.value.value == "function"
_fixture_scope/opnd@+15.1:drop isinstance(kw.value, ast.Constant)
_fixture_scope/opnd@+15.2:drop kw.value.value == "function"
_fixture_scope/cmp@+15.1:ne kw.value.value == "function"
NOT LISTED other-call 4
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _child_env_call --check work/141/05-build-report.md; echo "exit $?"
_child_env_call/and@+2.1:swap isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "child_env"
_child_env_call/opnd@+2.1:drop isinstance(node, ast.Call)
_child_env_call/opnd@+2.2:drop isinstance(node.func, ast.Name)
_child_env_call/opnd@+2.3:drop node.func.id == "child_env"
_child_env_call/cmp@+2.1:ne node.func.id == "child_env"
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
CHECK 5 of 5 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _isolating --check work/141/05-build-report.md; echo "exit $?"
_isolating/and@+2.1:swap isinstance(node, ast.Constant) and isinstance(node.value, str)
_isolating/opnd@+2.1:drop isinstance(node, ast.Constant)
_isolating/opnd@+2.2:drop isinstance(node.value, str)
_isolating/and@+3.1:swap s[:1] == "-" and bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
_isolating/opnd@+3.1:drop s[:1] == "-"
_isolating/cmp@+3.1:ne s[:1] == "-"
_isolating/opnd@+3.2:drop bool(ISOLATE & set(itertools.takewhile(PY_FLAGS.__contains__, s[1:])))
NOT LISTED other-call 5
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 7
CHECK 7 of 7 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _argv --check work/141/05-build-report.md; echo "exit $?"
_argv/cmp@+2.1:ne kw.arg == "args"
_argv/or@+3.1:swap name == "create_subprocess_exec" or len(parts) != 1 or not isinstance(parts[0], (ast.List, ast.Tuple))
_argv/opnd@+3.1:drop name == "create_subprocess_exec"
_argv/cmp@+3.1:ne name == "create_subprocess_exec"
_argv/opnd@+3.2:drop len(parts) != 1
_argv/cmp@+3.2:eq len(parts) != 1
_argv/cmp@+3.2:lt len(parts) != 1
_argv/cmp@+3.2:gt len(parts) != 1
_argv/opnd@+3.3:drop not isinstance(parts[0], (ast.List, ast.Tuple))
_argv/not@+3.1:drop not isinstance(parts[0], (ast.List, ast.Tuple))
NOT LISTED other-call 2
NOT LISTED subscript 2
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 3
CONJUNCTS 10
CHECK 10 of 10 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _sys_executable --check work/141/05-build-report.md; echo "exit $?"
_sys_executable/and@+2.1:swap isinstance(node, ast.Attribute) and node.attr == "executable" and getattr(node.value, "id", None) == "sys"
_sys_executable/opnd@+2.1:drop isinstance(node, ast.Attribute)
_sys_executable/opnd@+2.2:drop node.attr == "executable"
_sys_executable/cmp@+2.1:ne node.attr == "executable"
_sys_executable/opnd@+2.3:drop getattr(node.value, "id", None) == "sys"
_sys_executable/cmp@+2.2:ne getattr(node.value, "id", None) == "sys"
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 6
CHECK 6 of 6 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_aliases --check work/141/05-build-report.md; echo "exit $?"
_spawn_aliases/test@+3.1:negate isinstance(n, ast.ImportFrom)
_spawn_aliases/and@+4.1:swap a.asname and a.name in names
_spawn_aliases/opnd@+4.1:drop a.asname
_spawn_aliases/opnd@+4.2:drop a.name in names
_spawn_aliases/cmp@+4.1:not-in a.name in names
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 5
CHECK 5 of 5 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_problem --check work/141/05-build-report.md; echo "exit $?"
_spawn_problem/test@+3.1:negate isinstance(f, ast.Attribute)
_spawn_problem/cmp@+5.1:not-in name in ALWAYS_SPAWNS
_spawn_problem/cmp@+7.1:in name not in ENV_SPAWNS
_spawn_problem/cmp@+9.1:ne kw.arg == "env"
_spawn_problem/or@+10.1:swap not env or not _child_env_call(env[0])
_spawn_problem/opnd@+10.1:drop not env
_spawn_problem/not@+10.1:drop not env
_spawn_problem/opnd@+10.2:drop not _child_env_call(env[0])
_spawn_problem/not@+10.2:drop not _child_env_call(env[0])
_spawn_problem/or@+12.1:swap name == "create_subprocess_shell" or any(kw.arg is None or kw.arg in SHELL_KEYS for kw in call.keywords)
_spawn_problem/opnd@+12.1:drop name == "create_subprocess_shell"
_spawn_problem/cmp@+12.1:ne name == "create_subprocess_shell"
_spawn_problem/opnd@+12.2:drop any(kw.arg is None or kw.arg in SHELL_KEYS for kw in call.keywords)
_spawn_problem/or@+12.2:swap kw.arg is None or kw.arg in SHELL_KEYS
_spawn_problem/opnd@+12.3:drop kw.arg is None
_spawn_problem/cmp@+12.2:is-not kw.arg is None
_spawn_problem/opnd@+12.4:drop kw.arg in SHELL_KEYS
_spawn_problem/cmp@+12.3:not-in kw.arg in SHELL_KEYS
_spawn_problem/and@+15.1:swap isinstance(n, ast.Constant) and isinstance(n.value, str)
_spawn_problem/opnd@+15.1:drop isinstance(n, ast.Constant)
_spawn_problem/opnd@+15.2:drop isinstance(n.value, str)
_spawn_problem/or@+16.1:swap not argv or not _sys_executable(argv[0]) or not rest
_spawn_problem/opnd@+16.1:drop not argv
_spawn_problem/not@+16.1:drop not argv
_spawn_problem/opnd@+16.2:drop not _sys_executable(argv[0])
_spawn_problem/not@+16.2:drop not _sys_executable(argv[0])
_spawn_problem/opnd@+16.3:drop not rest
_spawn_problem/not@+16.3:drop not rest
_spawn_problem/test@+18.1:negate any(_isolating(n) for n in argv)
NOT LISTED other-call 12
NOT LISTED subscript 3
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 3
CONJUNCTS 29
CHECK 29 of 29 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/conjuncts.py tests/test_stale_bytecode.py _wider_spawns --check work/141/05-build-report.md; echo "exit $?"
_wider_spawns/not@+6.1:drop not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
_wider_spawns/cmp@+8.1:in "wider" not in [_fixture_scope(d) for d in node.decorator_list]
_wider_spawns/test@+12.1:negate isinstance(sub, ast.Call)
_wider_spawns/test@+13.1:negate why
NOT LISTED other-call 10
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 4
CHECK 4 of 4 listed covered, 0 missing, 0 unknown
exit 0
```

check_pipeline (04 Runs 6), after the mutants, suite and `--check` runs, before the log line (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-141-r2-nqml85h7/pyc-6ms6l1il python3 scripts/check_pipeline.py`, exit 1), lines naming 141 and the summary lines that fail, plus UNTRACKED CHANGE / UNCOMMITTED STEP / STASH / SKIPPED:
```
141: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
STUCK: 142, 143, 144, 145
I3 FAIL: 122, 141
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 141 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1835 passed, 1 skipped in 331.30s (0:05:31)' vs '1 failed, 1794 passed, 1 skipped in 319.18s (0:05:19)')
UNTRACKED CHANGE: none
UNCOMMITTED STEP: none
STASH: none
SKIPPED: none
```
`I3 FAIL: 141` stays until I3 writes a PASS round (item 071); the INCOMPLETE entry is the round 2 `Suite:` line waiting for this round's I2 log line, written next by `--log`; it clears then. The 122 and STUCK lines are other items. No `Mutant rows:` / `Mutant base:` or heading entry names 141 (29 round 2 marker pairs equal their fenced ROWS and BASE lines).

File count (item 123) after the build commit 09546bc, before the log line; the same commands print no path, so nothing else outside work/ and logs/ changed in this round:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
The round 2 log field is the build count printed before the build commit, `2 files changed` (tests/conftest.py and tests/test_stale_bytecode.py, committed in 09546bc), as round 1 logged its build count.

Round 2 deviations: none. Every 04 round 2 code block was pasted as given; the only choices were the conftest line wrap (04 gave the limit, not the break points) and writing s41-s43 as plain strings instead of f-strings (no `{}` field; same text). No plan error found; nothing written back to I1. CONJUNCTS equal I1's predictions for all eight functions; every 04-named killer is in its row's failed set; 0 survivors.

Recurring issues checked (round 2). I read logs/recurring-issues.md first (all entries). Open or ESCALATED entries: RI-001 (ESCALATED), RI-014, RI-016, RI-017 (OPEN). Checked against each:
- RI-001: the new refusals are filter rules on spawns; measured on the real tree at the build: 6 wider fixtures, 0 flagged (T10 list above, same as round 1 and I3's re-run); every new refusal fires on its own synthetic row (s20-s43, 24 rows pass).
- RI-014: nothing new reads git history or depends on clone depth (T8/T10/T12 parse source text).
- RI-016: all 114 rows ran through scripts/mutants.py at 09546bc (holding build + 05 round 2 build part), each run `BASE exit 0`, CLEAN 0 lines, FILE hashes equal to the sha, the same 89 (call 1) or 1 (call 2) ids on every row (no IDS CHANGED); kills count only ids that passed in BASE.
- RI-017: no HTML comment added to 05 or the code; tests/test_md_comments.py passes in the full suite.
Also applied: RI-002 (every unknown argv form, a `**` keyword, a missing argv and a non-str element fail closed: s21-s28, s32, s37; no value defaulted; missing-data grep in the build part), RI-006 (counts copied from command output: CONJUNCTS, ROWS, BASE, `grep -c .`, pytest lines; T8 docstring has no typed total), RI-008 (oldest-python compile by test_safety on 3.11; no py_compile), RI-012 (AST nodes, and T12 puts the in-text negatives `-cI`, `-mIPython`, `-WE`, `-XI`, `pI` beside the positives), RI-015 (this item; env line pasted, one pyc dir for every round 2 command), RI-018 (the known 122 line is the only suite failure besides this item's own in-progress lines).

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

After the build commit 37af812 (before the log line), the same commands print no path, so nothing else outside work/ and logs/ changed in this round:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
The log field stays the build count, `7 files changed` (the seven paths above, committed in 37af812), as in 140/05 round 1.

## Recurring issues checked
I read logs/recurring-issues.md first. Open or ESCALATED entries: RI-001 (ESCALATED), RI-014, RI-016, RI-017 (OPEN). Checked against each:
- RI-001: the one filter rule here ("wider-scoped fixture") is measured, not assumed: the AST walk itself lists 6 wider fixtures and 0 flagged on 2026-12-09 (Run 2), equal to 03's 6 of 12, and T10 pins the exact list. The option-cluster premise is measured by T4 legs (h)/(i) on 3.13 and 3.11 (both pass). 15 of 19 synthetic cases flagged, 4 not (s2, s4, s6, s17), as designed.
- RI-014: no new check reads git history or depends on clone depth; T10 walks the working tree; the Done line uses a worktree only as a clean copy.
- RI-016: every mutant ran through scripts/mutants.py at 37af812 (holding build + 05 build part), each run with `BASE exit 0`, CLEAN 0 lines, FILE hashes equal to the sha, and the same 48 (call 1) or 1 (call 2) ids on every row (no IDS CHANGED). Kills count only ids that passed in BASE.
- RI-017: I_FLAG_RULE holds no `<!--`; 05 adds no HTML comment; tests/test_md_comments.py passes in the full suite.
Also applied: RI-002 (every unknown fails closed: scope, env, receiver, guard override; no value defaulted; missing-data grep above), RI-006 (all counts copied from command output: ROWS lines, CONJUNCTS lines, `grep -c .`, pytest lines), RI-008 (oldest-python compile by test_safety on 3.11; no py_compile), RI-012 (AST nodes, not text), RI-015 (this item; env line pasted twice, new pyc dir after the deliberate unguarded `--help`), RI-018 (the known 122 line is the only suite failure).

Guardrail status lines (A1 copies these on main, item 036):
RI-015: guardrail built (141, rounds 1-2): mutants.py loads probe_guardrails.py with the builtin compile (no pyc read or written; T1/T2/T3, M1/M1c KILLED); I_FLAG_RULE pinned once in i2/i3/a1 right after BYTECODE (T11, M9/M9b KILLED); static wider-fixture check with child_env, argv only `[sys.executable, <str literals>]` (positional or `args=`), no shell=/executable=/** keyword, spawn aliases from `from ... import ... as` (T6-T10, T12; round 2: 78 key rows + 36 hand rows, 114 of 114 KILLED at 09546bc). Limit: a text pin is not obedience; the static check reads spawn calls in a wider fixture's own def only, not through helpers, assignment, functools.partial or getattr, and not what the child program runs. Stays GUARDED.
RI-001: no new occurrence; this item's filter count measured and pinned (T10).

Deviations summary: only Deviation 1 above (T1 leg order). No plan error found; nothing written back to I1. Every predicted key was printed and every printed key was predicted; every 04-named killer is in its row's failed set; 0 survivors.
