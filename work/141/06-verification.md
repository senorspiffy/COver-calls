# 06 Verification - 141
Verdict: FAIL (round 1; earlier rounds: none)
Sent back to: I1 I2
Scratch dir: /tmp/scratch/i3-141-r1-5x1p4gll

Round 1 (I3, 2026-12-09 UTC). Inputs: work/141/request.md, 01-05, logs/recurring-issues.md, templates/verification.md. Head checked: 3b1fd73 (build 37af812 + I2's 05 and log line; `git diff --stat 37af812 3b1fd73` lists only logs/implementation/2026-12-09.md and work/141/05-build-report.md). All my runs are in my own worktree `/tmp/scratch/i3-141-r1-5x1p4gll/wt` of 3b1fd73 (and two throw-away worktrees of 37af812 and b9367d8 for the Done line, removed after). I ran no `git stash`.

## I1 audit (plan vs research)
- 03 is READY and check_handoff passes (output below). 04 keeps Decisions 1-4 and steps 1-8; every one has a Rule trace line, and the 4 parked items carry R3's reasons. C1-C8 tighten 03 with a source or a reason (getopt.c, the pytest.fixture signature, the compile() repeated-keyword rule). C5 (guard set last in `child_env`) changes 03 step 5's dict order. This is a sourced tightening (an override could undo 03's order), pinned by T6 and M11, so it is not an unsourced addition.
- Problem 1 (I1, then I2): argv passed as a keyword is not checked. 03 step 6 flags a spawn "with a literal list/tuple argv holding `"-I"` or `"-E"`". 04 C2 narrows the search to "every positional argument" (`for a in call.args`). So `subprocess.run(args=[sys.executable, "-I", "-c", "1"], env=child_env())` in a session fixture is not flagged. This fails open: under `-I` the child ignores the PYTHONDONTWRITEBYTECODE that child_env sets, which is the exact case the rule exists for. My probe k1 (below) returns `([], ['k1::fx'])`. Fix: also walk the `args` keyword value (or every keyword value except `env`), add a synthetic case of this shape (flagged), and add a mutant row that only that case kills.
- Problem 2 (I1): shell-string spawns are not handled and not named as a limit. `subprocess.run("python3 -I x.py", shell=True, env=child_env())` (k2) and `asyncio.create_subprocess_shell("python3 -E x.py", env=child_env())` (k3) are not flagged, because `_isolating` needs the literal to start with `-`. This is outside 03's "list/tuple argv" wording, but the Limit paragraph (03 Decision 4, the conftest comment, 05) names only fixture -> helper -> subprocess. I1 picks one of two fixes: (a) fail closed, by flagging a shell spawn (`create_subprocess_shell`, or `shell=` not a literal False) whose string holds an `-I`/`-E` token, or every shell spawn in a wider fixture; or (b) name it as a stated limit in 04, the conftest comment and the 05/06 Limit paragraph. If (a), add a case and a killing mutant.
- Problem 3 (I1): C1's "takes no value" clause has no fixture that tests it. 04 C1/Extra research 1 says `-Wignore::ImportWarning` is `-W` with a value, so its `I` is not an option, and only the no-value letters (PY_FLAGS) form a cluster. My probe p3 (`takewhile(PY_FLAGS.__contains__, ...)` -> `takewhile(str.isalpha, ...)`) SURVIVES (0 failed of 48, run B). s2 stays unflagged under that mutant only because takewhile stops at the `:` in `-Wignore::ImportWarning`. No case puts a value-taking letter directly before I or E. The build itself is correct here (k4 `[sys.executable, "-mIPython"]` gives no flag, as C1 says), but nothing pins it. The mutant only adds flags (fail closed), but the `_isolating` docstring and C1 both state this clause (precedent: 140/06 round 1 Problem 3). Fix: add negatives such as `-mIPython`, `-WE`, `-XI` or `-cI` (a small `_isolating` table, or extra elements in s2). p3 must then be KILLED.

## I2 audit (build vs plan)
- Line by line against 04 Files 1-5: the four fenced code blocks in 04 (mutants.py load, the module constants, the five helpers, `child_env`) each appear byte for byte in the build (a script compared each block, with the indent removed, against the files at 3b1fd73: True for all 4). The mutants.py diff b9367d8..37af812 is the load block plus the docstring sentence only. The conftest diff is `import os`, `child_env` and the 03 step 5 sentences, appended to the 137 comment word for word.
- I_FLAG_RULE (I was asked to check the wording and the pin): the constant equals 03 L74's quoted sentence byte for byte (script: `03 L74 == I_FLAG_RULE: True`). In each of i2-builder.md, i3-verifier.md and a1-auditor.md the new text equals the old text with `(item 107).` replaced by `(item 107). ` + I_FLAG_RULE, once (script: True for all 3; `(item 107).` occurred once in each old file). So the edit is a pure insertion right after BYTECODE, on the same line. The counts are i2 1, i3 1, a1 1, run-item.md 0, and I_FLAG_RULE holds no `<!--`.
  - Its fact clauses are pinned by T4/T5, which I re-ran on 3.13 and 3.11. That `-I`/`-E` ignore both variables is legs (a)/(b). That `-I -B -X pycache_prefix=<dir>` prints `True <dir>` is legs (c)/(d); my own check line under those flags is pasted below. That `-m py_compile` writes a pyc despite `-B` is leg (f). That the builtin compile writes none is leg (g). That a relative prefix lands in cwd is leg (e), which backs "(the absolute path ...)".
  - Accurate: yes. Pinned: yes (T11, which my mutants M9b, p5 and p6 each fail).
  - Limit (03 Decision 4, copied): a text pin proves the sentence exists, not that a manual command obeyed it. The static check sees direct spawns in a fixture body only, not fixture -> helper -> subprocess.
- Connectivity re-done (grep in the worktree): `_fixture_scope` and `_spawn_problem` are called by `_wider_spawns`. `_child_env_call` and `_isolating` are called by `_spawn_problem`. `_wider_spawns` is called by T8 and T10, `child_env` by T6 (and it is T10's accepted env value), `_PG_PATH` by the load, and I_FLAG_RULE by T11. No TODO. No ccbot/ or config/ change (`git diff --stat b9367d8 3b1fd73 -- ccbot config` is empty).
- Grep reasons in 05: the missing-data grep gives 38 hits in ccbot/, all unchanged, and the `+`-line grep prints nothing. Agreed.
- Data-hole edges: no data window. The analogue is absent inputs. An unknown scope (`**`, a non-literal, a positional) is wider (d6-d8, d11, s3, s14, s15). An absent env or `**kw` is flagged (s1, s19). An absent oldest python gives a skip with text. The fail-open gaps are Problems 1 and 2.
- RI-012 / item 059: the check reads AST nodes and str literals, not error text. It does classify argv strings by their text (`_isolating`). It has in-text negatives: `"pI"` (I not after a leading `-`) and `-Wignore::ImportWarning` (I inside a value). Problem 3 is the missing negative for a value-taking letter followed by I/E.
- Item 062: not a simulator. N/A. Rule the person follows (001): none changed.
- Deviation 1 in 05 (T1's control leg runs first) is accepted. It keeps the same asserts and the same dirs.
- BUG check (step 3), the fix and the guardrail are both in place. The guardrail would have caught the original error:
  - Done line, unguarded `mutants.py --help` in a fresh worktree: pre-build b9367d8 leaves 1 pyc (`scripts/__pycache__/probe_guardrails.cpython-313.pyc`), and build 37af812 leaves 0 (pasted below).
  - M1 (the old exec_module load put back) fails T1[plain], T1[isolated], T2 and T3 (run A). So the original 137 A1 F1 error fails 4 tests.
  - My probe p1 is the request's own flag-only fix: `sys.dont_write_bytecode = True` before the old exec_module. It fails only T3 (the stale read, run B). This shows that C6 is needed, and that Decision 1 is stronger than the request's guardrail, as 03 says.
  - RI-002 default probe: no default was removed. The analogue is p2 (`**opts` read as function scope instead of wider), which is KILLED by d8 and s15 (run B).
- Mutant rows of 05: the 16 ROWS lines in 05 add up to 60 (38 key rows + 20 hand rows in call 1, 2 rows in call 2), and 60 runner lines in 05 say KILLED, with no SURVIVED and no ERROR. I re-ran 4 of them (M1, M11, sp08 = `_spawn_problem/opnd@+9.2:drop`, ht1). Each gave the same failed set as 05. 05's BASE lines quoted in prose: `BASE exit 0 | 48 ids | 37af8127171c | 48 passed, 0 skipped` (call 1), `BASE exit 0 | 1 ids | 37af8127171c | 1 passed, 0 skipped` (call 2).
- p4 (`dont_inherit=True` -> `False`, 04's M1b) SURVIVES, as 04 predicted. It confirms the equivalence note, so it is not a problem.
- Problem 4 (I2): rebuild per the revised 04 (Problems 1-3). Re-run every conjunct key of the changed functions and the new rows through `scripts/mutants.py --ref <new sha>`, with the five `--check` runs on the new 05.

## Tests re-run (output)
Bytecode guard (item 107; I_FLAG_RULE). Every pytest, mutants.py, conjuncts.py and check_* command and every probe below carried both variables. Mutant runs A-C, the targeted tests, the suite and the k-probes used the first pyc dir. Some commands ran without the variables: five `python3` one-off scripts that imported only the standard library (json, re, ast, subprocess, glob), which wrote the rows files, compared 04's code blocks and checked anchors; and the deliberately unguarded Done-line `--help` runs in the two throw-away worktrees. So I made a second pyc dir and used it for every later command (conjuncts, test_safety, the calendar skip check, check_pipeline). The one `-I` command I ran carried `-B -X pycache_prefix`.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy
$ python3 -I -B -X pycache_prefix=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv
```

check_handoff (re-run by me, exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy python3 scripts/check_handoff.py 141; echo "exit $?"
sources count (unique URLs in 01-research.md): 12
fact-check rows: 55
totals line: 55 rows -> 49 as-is, 4 fixed, 2 removed
PASS
exit 0
```

Targeted tests (04 Runs 2 selection, `-rA` filtered by `grep -E "wider fixtures|SKIPPED|FAILED|passed|failed|isolated_cli"`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy python3 -m pytest -q -p no:cacheprovider -rA tests/test_stale_bytecode.py tests/test_pipeline_check.py -k "stale or child_env or i_flag or bytecode or env_fact or wider or isolated or py_compile or spawn or fixture_scope"
wider fixtures: ['tests/conftest.py::runs', 'tests/conftest.py::synth_a', 'tests/test_realtest.py::bac', 'tests/test_realtest.py::data_root', 'tests/test_report.py::infeasible_csv', 'tests/test_report.py::quick']
PASSED tests/test_stale_bytecode.py::test_isolated_cli_guard[current]
PASSED tests/test_stale_bytecode.py::test_isolated_cli_guard[oldest]
52 passed, 845 deselected in 4.30s
```
Feasibility (RI-001), re-run: the AST walk lists 6 wider fixtures and 0 flagged, the same as 03's "6 of 12" and T10's list. Interpreters: current /usr/local/bin/python3 3.13.18. `which python3.10` prints nothing and `which python3.11` prints /usr/bin/python3.11, so T4[oldest] RAN on 3.11 and passed (not skipped).

Python >= 3.10 (items 027, 032): test_every_py_compiles_on_oldest_python ran on python3.11 (not skipped):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 -m pytest -q -p no:cacheprovider -rA tests/test_safety.py -k oldest
PASSED tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed, 8 deselected in 0.22s
```

Full suite, my worktree of 3b1fd73, 07:22:16 to 07:27:39 UTC (tail):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy python3 -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1794 passed, 1 skipped in 321.97s (0:05:21)
```
The one failure is the known 122 line (RI-018, item 071). Its E lines are `I3 FAIL: 122`, `LOOP LIMIT: 122 (round 4 ...)`, `141: in progress (FULL: next 06)`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none` and `SKIPPED: none`. The skip is tests/test_calendar.py:110 (`could not import 'exchange_calendars'`), the offline skip. This is the same count as 05's `Suite:` line.

Done line (03 step 8, 04 Runs 4). Fresh throw-away worktrees of the pre-build b9367d8 and the build 37af812, each with no pyc first:
```
== done-old b9367d8
$ find scripts -name "*.pyc" | wc -l
0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 scripts/mutants.py --help >/dev/null; echo "exit $?"
exit 0
$ find scripts -name "*.pyc"
scripts/__pycache__/probe_guardrails.cpython-313.pyc
1
== done-new 37af812
$ find scripts -name "*.pyc" | wc -l
0
$ env -u PYTHONDONTWRITEBYTECODE -u PYTHONPYCACHEPREFIX python3 scripts/mutants.py --help >/dev/null; echo "exit $?"
exit 0
$ find scripts -name "*.pyc"
0
```
1 pyc before the fix, 0 after. The request's Done line holds.

Static-check probes, no mutation: `_wider_spawns(_case(S, body), cid)` imported from tests/test_stale_bytecode.py at 3b1fd73, with S = `@pytest.fixture(scope="session")`:
```
$ cd tests && PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-e6d43cxy python3 - <<'EOF'   # k1-k5 bodies below
k1 subprocess.run(args=[sys.executable, "-I", "-c", "1"], env=child_env())
k2 subprocess.run("python3 -I x.py", shell=True, env=child_env())
k3 asyncio.create_subprocess_shell("python3 -E x.py", env=child_env())
k4 subprocess.run([sys.executable, "-mIPython"], env=child_env())
k5 subprocess.run([sys.executable, "-I"], env=child_env())
output:
k1 ([], ['k1::fx'])
k2 ([], ['k2::fx'])
k3 ([], ['k3::fx'])
k4 ([], ['k4::fx'])
k5 (['k5:6 fx -I or -E in argv'], ['k5::fx'])
$ find /tmp/scratch/i3-141-r1-5x1p4gll/wt -name '*.pyc' | wc -l
0
```
k5 is the positive control. k1 is Problem 1 (fails open), k2/k3 are Problem 2 (fail open, not named), and k4 is correct but unpinned (Problem 3).

Mutants, `scripts/mutants.py --ref 3b1fd73` (a commit that holds build 37af812 and 05). Rows files are /tmp/scratch/i3-141-r1-5x1p4gll/rows/{A,B,C}.json, written by me. Each anchor occurs once at 3b1fd73 (checked by script).
- Run A: 4 of I2's rows re-run.
- Run B: my probes. p1 is the request's flag-only fix (`sys.dont_write_bytecode = True` + the old exec_module). p2 reads `**opts` as function scope. p3 is `PY_FLAGS.__contains__` -> `str.isalpha`. p4 is `dont_inherit=False` (04's equivalent M1b).
- Run C: the agent-text pin. M9b re-run. p5 adds an extra space inside I_FLAG_RULE in i2-builder.md. p6 puts I_FLAG_RULE on a new line after BYTECODE in a1-auditor.md.

Run A whole output:
```
SCRATCH created /tmp/scratch/i3-141-r1-5x1p4gll/mut-A
REF 3b1fd73 = 3b1fd73894180cd08c21a565b2cf60c17c261a9a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3b1fd7389418:pyproject.toml
FILE scripts/mutants.py sha256 1d666af097d99c367f8b2192e9833e79903d6b55baf4205189cce6ba0ab4657d == 3b1fd7389418:scripts/mutants.py
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 3b1fd7389418:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 3b1fd7389418:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-A/tmpyl4uycpg/pyc-base-1tl76nwy
BASE exit 0 | 48 ids | 3b1fd7389418 | 48 passed, 0 skipped
M1 KILLED | 4 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-A/tmpyl4uycpg/pyc-0-c426kans
    FAILED tests.test_stale_bytecode::test_mutants_help_writes_no_pyc[isolated]
    FAILED tests.test_stale_bytecode::test_mutants_help_writes_no_pyc[plain]
    FAILED tests.test_stale_bytecode::test_mutants_import_writes_no_pg_pyc
    FAILED tests.test_stale_bytecode::test_mutants_never_reads_stale_pg_pyc
RESTORED scripts/mutants.py sha256 1d666af097d9
M11 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-A/tmpyl4uycpg/pyc-1-hqyqyf30
    FAILED tests.test_stale_bytecode::test_child_env_helper
RESTORED tests/conftest.py sha256 8572a3654b36
sp08 KILLED | 3 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-A/tmpyl4uycpg/pyc-2-kebgb1t2
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s11]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s12]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s9]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ht1 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-A/tmpyl4uycpg/pyc-3-oftzghpj
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s2]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
ROWS 4
```

Mutant base: 48 ids at 3b1fd7389418
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Killer named in 04/05 (in failed set) | Failed |
|---|---|---|---|---|---|
| M1 | M1 | load back to `_spec.loader.exec_module(_pg)` | KILLED 4 of 48 | T1 T2 T3: yes | test_mutants_help_writes_no_pyc[isolated], [plain], test_mutants_import_writes_no_pg_pyc, test_mutants_never_reads_stale_pg_pyc |
| M11 | M11 | child_env order back to 03's (guard before extra) | KILLED 1 of 48 | T6: yes | test_child_env_helper |
| _spawn_problem/opnd@+9.2:drop | sp08 | `if not env or not _child_env_call(env[0]):` -> `if not env:` (03 M3) | KILLED 3 of 48 | s9: yes | s9, s11, s12 |
| ht1 | ht1 | `itertools.takewhile` -> `filter` | KILLED 1 of 48 | s2: yes | s2 |

Run B whole output:
```
SCRATCH created /tmp/scratch/i3-141-r1-5x1p4gll/mut-B
REF 3b1fd73 = 3b1fd73894180cd08c21a565b2cf60c17c261a9a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3b1fd7389418:pyproject.toml
FILE scripts/mutants.py sha256 1d666af097d99c367f8b2192e9833e79903d6b55baf4205189cce6ba0ab4657d == 3b1fd7389418:scripts/mutants.py
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 3b1fd7389418:tests/conftest.py
FILE tests/test_stale_bytecode.py sha256 03e246204cdd0c0a5ff8b733e68f4bef0c27e6028e14cdcdca950982a06681dd == 3b1fd7389418:tests/test_stale_bytecode.py
CLEAN 0 lines
SELECT tests/test_stale_bytecode.py
ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-B/tmpzzgne1x1/pyc-base-x5jxf5cm
BASE exit 0 | 48 ids | 3b1fd7389418 | 48 passed, 0 skipped
p1 KILLED | 1 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-B/tmpzzgne1x1/pyc-0-gv3jnp9o
    FAILED tests.test_stale_bytecode::test_mutants_never_reads_stale_pg_pyc
RESTORED scripts/mutants.py sha256 1d666af097d9
p2 KILLED | 2 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-B/tmpzzgne1x1/pyc-1-n05f_xbf
    FAILED tests.test_stale_bytecode::test_fixture_scope_table[d8]
    FAILED tests.test_stale_bytecode::test_wider_spawn_check_flags_synthetic[s15]
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
p3 SURVIVED | 0 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-B/tmpzzgne1x1/pyc-2-2tffa_7k
RESTORED tests/test_stale_bytecode.py sha256 03e246204cdd
p4 SURVIVED | 0 failed of 48 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-B/tmpzzgne1x1/pyc-3-s4jq_1oq
RESTORED scripts/mutants.py sha256 1d666af097d9
ROWS 4
```

Mutant base: 48 ids at 3b1fd7389418
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | Meaning |
|---|---|---|---|---|
| p1 | p1 | `sys.dont_write_bytecode = True` then old `exec_module` (the request's flag) | KILLED 1 of 48 | only T3 (stale read) catches it; C6 is needed |
| p2 | p2 | `kw.arg is None` -> `return "function"` (unknown `**opts` defaulted) | KILLED 2 of 48 | d8, s15 (RI-002 fail-closed pinned) |
| p3 | p3 | `PY_FLAGS.__contains__` -> `str.isalpha` | SURVIVED 0 of 48 | Problem 3: "takes no value" clause unpinned |
| p4 | p4 | `dont_inherit=True` -> `False` (04 M1b) | SURVIVED 0 of 48 | equivalent, as 04 states (no `__future__` import in mutants.py) |

Run C whole output:
```
SCRATCH created /tmp/scratch/i3-141-r1-5x1p4gll/mut-C
REF 3b1fd73 = 3b1fd73894180cd08c21a565b2cf60c17c261a9a
FILE .claude/agents/a1-auditor.md sha256 9f453c2d878141b6fbd24fce5678da4a0e78a6c884bb6336b759640682f44728 == 3b1fd7389418:.claude/agents/a1-auditor.md
FILE .claude/agents/i2-builder.md sha256 c64317df92afb25bff0973510a11bdb473a89ee815819e766bbc87deae594c33 == 3b1fd7389418:.claude/agents/i2-builder.md
FILE .claude/agents/i3-verifier.md sha256 369e22407b80c9ca07b5877eefeec99be594d7a34000908dc7e962971473a1c0 == 3b1fd7389418:.claude/agents/i3-verifier.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 3b1fd7389418:pyproject.toml
FILE tests/conftest.py sha256 8572a3654b362860b65bd83a7a9a6da3f050bc12ed89e6eae4653c26141cc336 == 3b1fd7389418:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 6f5635defaf6d7bf0f7784883e80d156cc15d68637086708fa8cb59576562786 == 3b1fd7389418:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k i_flag_rule
ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-C/tmpxeejhv1v/pyc-base-_im77jj4
BASE exit 0 | 1 ids | 3b1fd7389418 | 1 passed, 0 skipped
M9b KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-C/tmpxeejhv1v/pyc-0-rlmpsmzy
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/i3-verifier.md sha256 369e22407b80
p5 KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-C/tmpxeejhv1v/pyc-1-7eae1n6l
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/i2-builder.md sha256 c64317df92af
p6 KILLED | 1 failed of 1 ids | ENV True /tmp/scratch/i3-141-r1-5x1p4gll/mut-C/tmpxeejhv1v/pyc-2-74knf_7t
    FAILED tests.test_pipeline_check::test_i_flag_rule_in_three_agents
RESTORED .claude/agents/a1-auditor.md sha256 9f453c2d8781
ROWS 3
```

Mutant base: 1 ids at 3b1fd7389418
Mutant rows: 3

| Key or id | Runner id | Mutation | Outcome | Killer |
|---|---|---|---|---|
| M9b | M9b | i3-verifier.md `(item 107). Under` -> two spaces | KILLED 1 of 1 | T11 (adjacency) |
| p5 | p5 | i2-builder.md "whatever `-B` says" with two spaces before "says" | KILLED 1 of 1 | T11 (count) |
| p6 | p6 | a1-auditor.md I_FLAG_RULE moved to the next line | KILLED 1 of 1 | T11 (adjacency) |

Compound checks, `--check` on 05 (item 125; each exits 0, every listed key covered):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _fixture_scope --check work/141/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _child_env_call --check work/141/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _isolating --check work/141/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_problem --check work/141/05-build-report.md; echo "exit $?"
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
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _wider_spawns --check work/141/05-build-report.md; echo "exit $?"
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

Compound checks, `--check` on this 06 (item 125). This 06 has a key row only for sp08, so the other keys are MISSING here, as expected. The I2 runs of those keys are covered in 05 (above, exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _fixture_scope --check work/141/06-verification.md; echo "exit $?"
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
MISSING _fixture_scope/test@+2.1:negate
MISSING _fixture_scope/test@+3.1:negate
MISSING _fixture_scope/test@+4.1:negate
MISSING _fixture_scope/cmp@+5.1:eq
MISSING _fixture_scope/cmp@+7.1:is-not
MISSING _fixture_scope/test@+9.1:negate
MISSING _fixture_scope/cmp@+12.1:is-not
MISSING _fixture_scope/cmp@+14.1:ne
MISSING _fixture_scope/and@+15.1:swap
MISSING _fixture_scope/opnd@+15.1:drop
MISSING _fixture_scope/opnd@+15.2:drop
MISSING _fixture_scope/cmp@+15.1:ne
CHECK 0 of 12 listed covered, 12 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _child_env_call --check work/141/06-verification.md; echo "exit $?"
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
MISSING _child_env_call/and@+2.1:swap
MISSING _child_env_call/opnd@+2.1:drop
MISSING _child_env_call/opnd@+2.2:drop
MISSING _child_env_call/opnd@+2.3:drop
MISSING _child_env_call/cmp@+2.1:ne
CHECK 0 of 5 listed covered, 5 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _isolating --check work/141/06-verification.md; echo "exit $?"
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
MISSING _isolating/and@+2.1:swap
MISSING _isolating/opnd@+2.1:drop
MISSING _isolating/opnd@+2.2:drop
MISSING _isolating/and@+3.1:swap
MISSING _isolating/opnd@+3.1:drop
MISSING _isolating/cmp@+3.1:ne
MISSING _isolating/opnd@+3.2:drop
CHECK 0 of 7 listed covered, 7 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _spawn_problem --check work/141/06-verification.md; echo "exit $?"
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
MISSING _spawn_problem/test@+3.1:negate
MISSING _spawn_problem/cmp@+4.1:not-in
MISSING _spawn_problem/cmp@+6.1:in
MISSING _spawn_problem/cmp@+8.1:ne
MISSING _spawn_problem/or@+9.1:swap
MISSING _spawn_problem/opnd@+9.1:drop
MISSING _spawn_problem/not@+9.1:drop
MISSING _spawn_problem/not@+9.2:drop
MISSING _spawn_problem/test@+11.1:negate
CHECK 1 of 10 listed covered, 9 missing, 0 unknown
exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i3-141-r1-5x1p4gll/pyc-h38b5rwv python3 scripts/conjuncts.py tests/test_stale_bytecode.py _wider_spawns --check work/141/06-verification.md; echo "exit $?"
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
MISSING _wider_spawns/not@+4.1:drop
MISSING _wider_spawns/cmp@+6.1:in
MISSING _wider_spawns/test@+10.1:negate
MISSING _wider_spawns/test@+11.1:negate
CHECK 0 of 4 listed covered, 4 missing, 0 unknown
exit 1
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat b9367d8 3b1fd73` lists .claude/agents/a1-auditor.md, .claude/agents/i2-builder.md, .claude/agents/i3-verifier.md, logs/implementation/2026-12-09.md, scripts/mutants.py, tests/conftest.py, tests/test_pipeline_check.py, tests/test_stale_bytecode.py, work/141/05-build-report.md; nothing in TRIGGER or TRIGGER_DIRS)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (open or ESCALATED); also RI-002, RI-006, RI-008, RI-012, RI-015, RI-018
- RI-001 (ESCALATED): the one filter rule ("wider-scoped fixture") was re-run. The AST walk gives 6 wider and 0 flagged, equal to 03's 6 of 12 and pinned whole by T10. The option-cluster premise is measured on 3.13 and 3.11 (T4 h/i pass).
- RI-014 (OPEN): no new check reads git history. T10 walks the working tree.
- RI-016 (OPEN): every mutant of mine ran through scripts/mutants.py at 3b1fd73 with `BASE exit 0`, CLEAN 0 lines, FILE hashes equal to the sha, and the same ids on every row. I re-ran 4 of I2's rows and got the same failed sets as 05.
- RI-017 (OPEN): this 06 holds no HTML comment, and I_FLAG_RULE holds no `<!--`.
- RI-002: the fail-closed reads are confirmed (p2 KILLED). Problems 1 and 2 are fail-open input forms in the static check. They are sent back now, before merge, so they are near misses, not occurrences.
- RI-006: every count is copied from command output (ROWS lines, the sum of 05's ROWS lines = 60, pytest lines).
- RI-008: oldest-python compile ran on 3.11. No py_compile was run.
- RI-012: in-text negatives exist for `-I` (`"pI"`, `-Wignore::ImportWarning`). The value-letter negative is missing (Problem 3).
- RI-015 (this item's RI): the fix holds (Done line 1 -> 0, M1/p1 KILLED). The guard env lines are pasted above.
- RI-018: the known 122 line is the only suite failure.

## Pipeline line (step 2)
check_pipeline line: `141: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))` (exit 1; also `I3 FAIL: 122, 141`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`, `STASH: none`, `SKIPPED: none`)

## Sent back / sent to Audit
Sent back to I1 and I2 (round 1). No 07 is written.
- I1: Problem 1. Walk the argv given as the `args=` keyword (or every keyword value but `env`), with a flagged synthetic case and a killing mutant.
- I1: Problem 2. Shell-string spawns (`shell=True`, `create_subprocess_shell`) holding `-I`/`-E`: either flag them (fail closed) with a case and a mutant, or name them as a limit in 04, the conftest comment and the 05/06 Limit paragraph.
- I1: Problem 3. Add negatives for a value-taking letter before I/E (`-mIPython`, `-WE`, `-XI`, `-cI`), so that p3 (`PY_FLAGS.__contains__` -> `str.isalpha`) is KILLED.
- I2: Problem 4. Rebuild per the revised 04. Re-run all conjunct keys of the changed helpers and the new rows through scripts/mutants.py at the new sha, with the `--check` runs on the new 05.
Everything else checks out and needs no change: mutants.py load (Done line 1 -> 0), child_env, T1-T11, and I_FLAG_RULE (wording accurate, byte-equal to 03, pinned once in i2/i3/a1 right after BYTECODE, 0 in run-item.md).
