# 05 Build report - 146
Scratch dir: /tmp/sp/i2-146-r1-2wacn8vm
Scratch dir: /tmp/sp/i2-146-r2-z57mti9p

Round 1 (I2, 2026-12-05). Built from work/146/04-build-plan.md (FIT WITH CHANGES, C1-C4). Base: cb7b2e3 (branch daily-fixes/2026-12-05).

## Changes made (file: what changed)
- `scripts/probe_guardrails.py`: module docstring gains 03 step 1g's sentence word for word; `BASELINE_EXCLUDE` (one entry, the 04 text) and `applied_ids(exclude, test_file)` after `RECORDED`; `run_pytest(..., deselect=())` adds `cmd += [f"--deselect={i}" for i in deselect]` and the docstring sentence; `_baseline(..., exclude)` computes `ids`, deselects them, adds the `else:` branch with `excluded id ran: <id>`, and prints `named` (`; deselected <id> (<reason>)` per id) on the baseline line; `_run_probe(..., exclude)` computes `ids`, passes `exclude` to `_baseline`, adds the `target excluded` check (startswith, C2) before the target-status block, and deselects `ids` in the mutant run; `main(..., exclude=BASELINE_EXCLUDE)` and `_probe_all(..., exclude)` pass the dict down. `classify`, `read_junit`, `junit_key`, `JunitError`, `_counts`, `_bad_lines`, `_recorded_marker` and PROBES are unchanged.
- `tests/test_probe_guardrails.py`: `import re`; FILES gains `tests/test_known.py` (test_ok, test_also pass; test_live fails) and `tests/test_known_bad.py` (test_ok passes; test_live, test_bad fail), both `from pkg import mod`; helper `_main_x`; `_EXCLUDE_CASES` table and `test_baseline_exclude_cases` parametrized k1-k8 (k6 patches `run_pytest` with the 04 wrapper); `test_baseline_exclude_shipped` (the pin). Existing tests unchanged.
- No other file outside work/ and logs/.

Changed-file count (item 123/128), at the build, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/probe_guardrails.py
 M tests/test_probe_guardrails.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both listed paths are this round's. Log field: `2 files changed`.

## Connectivity check
- [x] every new function/rule is used: `BASELINE_EXCLUDE` is `main`'s `exclude` default and is pinned by `test_baseline_exclude_shipped`; `applied_ids` is called in `_baseline` and `_run_probe` (and the pin); the `deselect` parameter of `run_pytest` is passed by both call sites; `exclude` flows `main` -> `_probe_all` -> `_run_probe` -> `_baseline`; `_main_x` is used by every k case; `_EXCLUDE_CASES` feeds `test_baseline_exclude_cases`; the two new FILES entries are used by k1-k4 and k7.
- [x] every input has a source, every output has a consumer: inputs are the `exclude` dict (shipped constant, or a test's dict) and the probe's `test_file`/`target`; outputs are the baseline line (`; deselected <id> (<reason>)`), the probe line's verdict (`ERROR (baseline: excluded id ran: <id>)`, `ERROR (baseline: target excluded)`) and the exit code, read by the person, A1's daily probe run and the tests.
- [x] every branch ends in a defined result: id for another file -> not applied (k2); excluded id that still runs -> `excluded id ran: <id>` ERROR (k6); excluded target (equal or prefix) -> `target excluded` ERROR, pytest not run (k4, k7); excluded id that matches nothing -> named only, probe judged on what ran (k8); any other baseline failure -> `exit <rc>, <counts>` ERROR (k3, k5); no applied id -> line byte-identical to before (existing tests). Timeout, pytest exit not 0/1 and missing junit keep their existing results (`results` stays None, so the new `else:` is not reached).
- [x] no leftover TODOs or unused files: `git diff -U0 HEAD -- scripts/probe_guardrails.py tests/test_probe_guardrails.py | grep -nE "^\+.*(: (float|int) = [0-9]|TODO|FIXME| > | < )"` printed nothing (exit 1); no new file.
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/` printed nothing, so 0 new or changed hits under ccbot/. The same grep on the two changed files prints one line, `scripts/probe_guardrails.py:83` (the RI-011-052 PROBES anchor string `... if conflicts is not None and merge[0].strip() else None`): pre-existing, unchanged, a string literal that is the mutation anchor, not code. No new dataclass field with a numeric default; no new `>`/`<` test (the new tests are `startswith`, `==`, `in`, truthiness of a list).
- Missing inputs: nothing is defaulted. An excluded id that is absent at the ref is named as passed (`deselected <id> (<reason>)`) and never read as a pass (k8); an excluded id that runs is an ERROR (k6).

## Test output (pasted, not summarized)
Environment (RI-015, item 107), the pyc dir made by the item's mkdtemp command inside the scratch dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66
```

Check 1 (pytest version):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 -m pytest --version
pytest 9.1.1
```

Check 2 (the test file; the parent count was taken from a scratch worktree of cb7b2e3, removed afterwards):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 -B -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py
...............................                                          [100%]
31 passed in 36.33s
$ (in <scratch>/wt-base at cb7b2e3) PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 -m pytest -q -p no:cacheprovider --collect-only tests/test_probe_guardrails.py | tail -2
22 tests collected in 0.06s
```
22 + 9 = 31, as 04 expects (k1-k8 and the pin). k7 and k8 measure pytest 9.1.1: prefix deselection holds (k7: 2 of 3 ran, `test_live` deselected by `::test_li`), and an id matching nothing is silent (k8: exit 0, both tests ran).

Check 5 (full suite), run from the repo root on the build files (23:47:29 to 23:53:12 UTC). Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 -m pytest -q`; tail of the output (the dot lines above it carry one `s` and one `F`; the FAILURES block is the known `check_pipeline.py` listing):
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1672 passed, 1 skipped in 342.33s (0:05:42)
```
Round 1's `Suite:` line (moved into this fence in round 2, item 082):
```
Suite: 1 failed, 1672 passed, 1 skipped in 342.33s (0:05:42)
```

Parent (main cf59d3b, logs/audit/2026-12-05.md L26): `1 failed, 1663 passed, 1 skipped`. 1663 + 9 = 1672, as 04 expects. The one failure is `test_repo_pipeline_has_no_skipped_items`, already failing on the parent: its message is check_pipeline's listing, whose only failing lines are `I3 FAIL: 122` and `LOOP LIMIT: 122` (parked item 122, item 071: expected, not a defect of this build). tests/test_mutants.py passes (no other failure).

Check 6 (`check_pipeline.py`, before the build commit):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/check_pipeline.py   (exit 1; lines other than `complete`/`LEGACY` kept)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
140: STUCK (FULL, opened 2026-11-30, 5 day(s) with request.md only)
141: STUCK (FULL, opened 2026-11-30, 5 day(s) with request.md only)
142: STUCK (FULL, opened 2026-11-30, 5 day(s) with request.md only)
143: STUCK (FULL, opened 2026-11-30, 5 day(s) with request.md only)
144: STUCK (FULL, opened 2026-11-30, 5 day(s) with request.md only)
145: STUCK (FULL, opened 2026-11-30, 5 day(s) with request.md only)
146: in progress (FULL: next 05)
STUCK: 140, 141, 142, 143, 144, 145
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-05 (0 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
UNTRACKED CHANGE: none
STASH: none
SKIPPED: none
```
The exit 1 comes from `I3 FAIL: 122` and `LOOP LIMIT: 122` (parked by the person, item 071). `git rev-parse --is-shallow-repository` printed `false`; `git fetch origin` exit 0.

Compound checks (04 Guardrail tests): conjunct keys of the three named functions, at the build commit ea74f41 (the file is byte-equal in the checkout: `git show ea74f41:scripts/probe_guardrails.py | cmp - scripts/probe_guardrails.py` printed nothing, exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
```
Every printed key has one row in the table below (first cell = the key); none is covered by an `equivalent:` line. `--check` output: in the round-1 check block after the table.

NOT LISTED kinds with n > 0 (items 114, 125):
- `_baseline` other-call 12: hand rows bo1 (`applied_ids(exclude, test_file)`), bo2 (`junit_key(i)`); M10 (the `run_pytest(..., deselect=ids)` call) and M9 (`"".join(...)`) cover the other two calls item 146 added. The other 8 calls (`run_pytest` result unpacking aside: `read_junit`, `sum`, `results.values`, `_counts` x3, `print` x2, `_bad_lines`) are on lines 146 did not change; none: unchanged lines, already exercised by the existing baseline tests (f, l, s3, h).
- `_baseline` subscript 2: bs1 (`exclude[i]`), bi1 (`ran[0]`, also the int-constant row). Both are 146 lines.
- `_baseline` binop 1: `scratch / f"base-{n}.xml"`; none: unchanged line (item 074).
- `_baseline` int-constant 5: bi1 (`ran[0]`); the other four (`(0, 1)` x2, `1 for s`, `rc != 0`) are on unchanged lines; `rc != 0` is also the cmp rows b07-b09.
- `applied_ids` other-call 1: ao1 (`split("::", 1)` -> `split(":", 1)`). subscript 1: as1 (`[0]` -> `[-1]`). int-constant 2: ai1 (maxsplit `1` -> `2`); the other constant is the `[0]` of as1.
- `_run_probe` other-call 25: ro1 (`applied_ids(exclude, tf)`), ro2 (`_baseline(..., exclude)`), M3 (the mutant-run `run_pytest(..., deselect=ids)`), M5 (`any(...)`); the other 21 calls are on lines 146 did not change; none: unchanged lines (items 074, 078).
- `_run_probe` subscript 21, binop 2, int-constant 2: `p["target"]` in the new `target excluded` line is kept by M5/r26 (dropping or changing it fails k4/k7); every other one is on an unchanged line; none: unchanged lines (items 074, 078).

Bytecode guard for the mutant run (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66
```

Mutants. Run at the build commit ea74f41 (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (`git diff --stat ea74f41 -- scripts/mutants.py` printed nothing). Rows file `/tmp/sp/i2-146-r1-2wacn8vm/gen/rows.json` and cell file `/tmp/sp/i2-146-r1-2wacn8vm/gen/meta.json`, written by `/tmp/sp/i2-146-r1-2wacn8vm/gen/gen_rows.py`, which exits 1 unless each anchor occurs exactly once in scripts/probe_guardrails.py (it printed `rows 67`). Rows: one per conjunct key (48), the plan ids M1-M10 (10, anchors copied from 04 Tests and checks 3; every one was unique, none lengthened), and 9 NOT LISTED hand rows. Selection: tests/test_probe_guardrails.py only (`--paths`). Command (23:54:44 to 00:31:48 UTC): `(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/mutants.py --ref ea74f41 --rows /tmp/sp/i2-146-r1-2wacn8vm/gen/rows.json --paths tests/test_probe_guardrails.py --scratch /tmp/sp/i2-146-r1-2wacn8vm/mut --timeout 300)`, exit 0. The table's Outcome and Failed cells are copied from the runner output by `/tmp/sp/i2-146-r1-2wacn8vm/gen/mktable.py`. Whole runner output:
```
REF ea74f41 = ea74f41cf5a27f00668a19a6f48aea2d3722d616
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ea74f41cf5a2:pyproject.toml
FILE scripts/probe_guardrails.py sha256 bb0702571f0fa3f73506004cada22854b10f70d9b32ab633a164dfec8575822e == ea74f41cf5a2:scripts/probe_guardrails.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == ea74f41cf5a2:tests/conftest.py
FILE tests/test_probe_guardrails.py sha256 b6cbae97e70e7819dbf41bf01e876794ef51920d61b663037e165607f1be6c63 == ea74f41cf5a2:tests/test_probe_guardrails.py
CLEAN 0 lines
SELECT tests/test_probe_guardrails.py
ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-base-a1h5d1qy
BASE exit 0 | 31 ids | ea74f41cf5a2 | 31 passed, 0 skipped
b01 KILLED | 16 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-0-y0r8v691
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b02 KILLED | 15 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-1-h__r303r
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b03 KILLED | 7 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-2-pq6mfoda
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b04 KILLED | 12 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-3-i9js91u6
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b05 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-4-gb3lo899
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b06 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-5-ddpw3o8m
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b07 KILLED | 12 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-6-uxlzp_r6
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b08 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-7-2lkbw09m
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b09 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-8-is5lexhx
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b10 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-9-e51xz7zw
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b11 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-10-rgphzv6c
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b12 KILLED | 12 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-11-ikgjpqxg
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b13 KILLED | 3 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-12-3m1w7rcx
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a01 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-13-z8746bd1
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a02 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-14-nrjswmvu
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a03 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-15-1kfh6rc7
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r01 KILLED | 17 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-16-j0foqtkf
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_recorded_without_live_results_is_na
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r02 KILLED | 16 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-17-23f4ek07
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r03 KILLED | 17 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-18-n92qb2bg
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_recorded_without_live_results_is_na
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r04 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-19-gfuoocta
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r05 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-20-xaneungd
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_without_live_results_is_na
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r06 KILLED | 16 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-21-ww3mxpg0
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r07 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-22-n22_g8hm
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r08 KILLED | 16 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-23-3zvui1ux
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r09 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-24-orfdguq3
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r10 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-25-2pcbhrfo
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r11 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-26-nsqq2dzn
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r12 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-27-jxrq2y39
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r13 KILLED | 15 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-28-tmmpoq_r
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r14 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-29-tqagwjul
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r15 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-30-sv417ui6
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r16 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-31-0xa9aa18
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r17 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-32-vdxob67k
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r18 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-33-c8qeqqmk
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r19 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-34-yahycaeu
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r20 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-35-wkxixxxz
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r21 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-36-i_4pd8lo
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r22 KILLED | 16 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-37-ihheftsw
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r23 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-38-0x9oyvvi
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r24 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-39-_qmum5_v
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r25 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-40-qi4kes70
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r26 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-41-2w87rt_i
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r27 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-42-a5vracb6
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r28 KILLED | 6 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-43-kjkalp0p
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r29 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-44-m3gikg2k
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r30 KILLED | 9 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-45-muxpb9ac
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r31 KILLED | 16 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-46-9wy29b6x
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r32 KILLED | 8 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-47-oex95zbk
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M1 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-48-ve_furg9
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M2 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-49-92hpfjt_
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M3 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-50-v9c7v4ra
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M4 KILLED | 2 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-51-bxw5bwcc
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M5 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-52-mj0id9zt
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M6 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-53-ykvvinfj
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M7 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-54-ilwh5m4e
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M8 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-55-j4_oqurz
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M9 KILLED | 3 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-56-izonzcgt
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M10 KILLED | 5 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-57-5vuttonx
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bo1 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-58-qk91r5bu
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bo2 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-59-nhawkm6i
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bs1 KILLED | 3 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-60-5z9lqoji
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bi1 KILLED | 1 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-61-or124_96
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
as1 KILLED | 8 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-62-_q1b0ojj
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ai1 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-63-xlvvvhz0
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ao1 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-64-cfhwwtlj
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ro1 SURVIVED | 0 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-65-4qisbira
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ro2 KILLED | 7 failed of 31 ids | ENV True /tmp/sp/i2-146-r1-2wacn8vm/mut/tmpxlllubjc/pyc-66-wtjwc20c
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ROWS 67
mutants exit 0
```

Mutant base: 31 ids at ea74f41cf5a2
Mutant rows: 67

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _baseline/test@+6.1:negate | b01 | `if timed_out:` -> `if not timed_out:` | KILLED | 16 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _baseline/cmp@+8.1:in | b02 | `rc not in (0, 1)` -> `in` | KILLED | 15 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _baseline/cmp@+15.1:is | b03 | `if results is not None:` -> `is None` | KILLED | 7 ids, first test_baseline_exclude_cases[k2], test_baseline_exclude_cases[k3] |
| _baseline/cmp@+16.1:not-in | b04 | `s in ("failed", "error")` -> `not in` | KILLED | 12 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/or@+17.1:swap | b05 | `rc != 0 or bad` -> `and` | SURVIVED | none |
| _baseline/opnd@+17.1:drop | b06 | drop `rc != 0` | SURVIVED | none |
| _baseline/cmp@+17.1:eq | b07 | `rc != 0` -> `==` | KILLED | 12 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/cmp@+17.1:lt | b08 | `rc != 0` -> `<` | SURVIVED | none |
| _baseline/cmp@+17.1:gt | b09 | `rc != 0` -> `>` | SURVIVED | none |
| _baseline/opnd@+17.2:drop | b10 | drop `bad` | SURVIVED | none |
| _baseline/cmp@+20.1:not-in | b11 | `junit_key(i) in results` -> `not in` | KILLED | 5 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/test@+21.1:negate | b12 | `if ran:` -> `if not ran:` | KILLED | 12 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/cmp@+23.1:is | b13 | `shown` IfExp `results is not None` -> `is None` | KILLED | test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k7], test_baseline_exclude_cases[k8] |
| applied_ids/cmp@+2.1:ne | a01 | `== test_file` -> `!=` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| applied_ids/cmp@+2.1:le | a02 | `== test_file` -> `<=` | SURVIVED | none |
| applied_ids/cmp@+2.1:ge | a03 | `== test_file` -> `>=` | KILLED | test_baseline_exclude_cases[k2], test_baseline_exclude_shipped |
| _run_probe/test@+2.1:negate | r01 | `if p.get("module"):` (code text) -> `if not` | KILLED | 17 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/not@+7.1:drop | r02 | `if not path.is_file()` -> `if path.is_file()` | KILLED | 16 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/cmp@+12.1:eq | r03 | `count != 1` -> `==` | KILLED | 17 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/cmp@+12.1:lt | r04 | `count != 1` -> `<` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/cmp@+12.1:gt | r05 | `count != 1` -> `>` | KILLED | test_mixed_run_reports_every_probe, test_recorded_without_live_results_is_na |
| _run_probe/cmp@+15.1:ne | r06 | `mutated == text` -> `!=` | KILLED | 16 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/cmp@+15.1:le | r07 | `mutated == text` -> `<=` | KILLED | test_mixed_run_reports_every_probe, test_skip_entry_and_json_cases |
| _run_probe/cmp@+15.1:ge | r08 | `mutated == text` -> `>=` | KILLED | 16 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/call@+17.1:rstrip | r09 | `p["file"].endswith(".py")` -> `.rstrip().endswith` | SURVIVED | none |
| _run_probe/call@+19.1:drop | r10 | `str(path)` -> `path` | SURVIVED | none |
| _run_probe/call@+22.1:rstrip | r11 | `p["file"].endswith(".json")` -> `.rstrip().endswith` | SURVIVED | none |
| _run_probe/call@+26.1:drop | r12 | `str(e)` -> `e` | SURVIVED | none |
| _run_probe/test@+28.1:negate | r13 | `if p.get("module"):` (code check) -> `if not` | KILLED | 15 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/cmp@+30.1:in | r14 | `mkey not in modules` -> `in` | KILLED | test_holds_exits_0, test_mixed_run_reports_every_probe |
| _run_probe/or@+33.1:swap | r15 | `not ok or ...` -> `and` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/opnd@+33.1:drop | r16 | drop `not ok` | SURVIVED | none |
| _run_probe/not@+33.1:drop | r17 | `not ok` -> `ok` | KILLED | test_holds_exits_0, test_mixed_run_reports_every_probe |
| _run_probe/opnd@+33.2:drop | r18 | drop `Path(where) != path.resolve()` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/cmp@+33.1:eq | r19 | `Path(where) != ...` -> `==` | KILLED | test_holds_exits_0, test_mixed_run_reports_every_probe |
| _run_probe/cmp@+33.1:lt | r20 | `Path(where) != ...` -> `<` | SURVIVED | none |
| _run_probe/cmp@+33.1:gt | r21 | `Path(where) != ...` -> `>` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/cmp@+38.1:in | r22 | `tf not in baselines` -> `in` | KILLED | 16 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/and@+41.1:swap | r23 | `problem is None and any(...)` -> `or` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/opnd@+41.1:drop | r24 | drop `problem is None` | SURVIVED | none |
| _run_probe/cmp@+41.1:is-not | r25 | `problem is None` -> `is not None` (target excluded line) | KILLED | test_baseline_exclude_cases[k4], test_baseline_exclude_cases[k7] |
| _run_probe/opnd@+41.2:drop | r26 | drop `any(...startswith...)` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/call@+41.1:lstrip | r27 | `p["target"].startswith(i)` -> `.lstrip().startswith` | SURVIVED | none |
| _run_probe/cmp@+43.1:is-not | r28 | `if problem is None:` (status block) -> `is not None` | KILLED | 6 ids, first test_baseline_exclude_cases[k4], test_baseline_exclude_cases[k5] |
| _run_probe/cmp@+45.1:is-not | r29 | `status is None` -> `is not None` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/cmp@+47.1:eq | r30 | `status != "passed"` -> `==` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/cmp@+49.1:is | r31 | `if problem is not None:` (return) -> `is None` | KILLED | 16 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k2] |
| _run_probe/test@+57.1:negate | r32 | classify IfExp `if timed_out` -> `if not timed_out` | KILLED | 8 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| M1 | M1 | no --deselect on the command line | KILLED | 5 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k3] |
| M2 | M2 | applied_ids returns every id | KILLED | test_baseline_exclude_cases[k2], test_baseline_exclude_shipped |
| M3 | M3 | mutant run without deselect | KILLED | test_baseline_exclude_cases[k1] |
| M4 | M4 | no `target excluded` check | KILLED | test_baseline_exclude_cases[k4], test_baseline_exclude_cases[k7] |
| M5 | M5 | target excluded by equality, not startswith | KILLED | test_baseline_exclude_cases[k7] |
| M6 | M6 | no dirty-baseline check | KILLED | 5 ids, first test_baseline_exclude_cases[k2], test_baseline_exclude_cases[k3] |
| M7 | M7 | no `excluded id ran` check | KILLED | test_baseline_exclude_cases[k6] |
| M8 | M8 | extra shipped entry | KILLED | test_baseline_exclude_shipped |
| M9 | M9 | baseline line names no deselected id | KILLED | test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k7], test_baseline_exclude_cases[k8] |
| M10 | M10 | baseline run without deselect | KILLED | 5 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k3] |
| bo1 | bo1 | _baseline NOT LISTED other-call: `applied_ids(exclude, test_file)` -> `list(exclude)` | KILLED | test_baseline_exclude_cases[k2] |
| bo2 | bo2 | _baseline NOT LISTED other-call: `junit_key(i)` -> `i` | KILLED | test_baseline_exclude_cases[k6] |
| bs1 | bs1 | _baseline NOT LISTED subscript: `exclude[i]` -> `i` | KILLED | test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k7], test_baseline_exclude_cases[k8] |
| bi1 | bi1 | _baseline NOT LISTED int-constant: `ran[0]` -> `ran[1]` | KILLED | test_baseline_exclude_cases[k6] |
| as1 | as1 | applied_ids NOT LISTED subscript: `[0]` -> `[-1]` | KILLED | 8 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k3] |
| ai1 | ai1 | applied_ids NOT LISTED int-constant: maxsplit `1` -> `2` | SURVIVED | none |
| ao1 | ao1 | applied_ids NOT LISTED other-call: `split("::", 1)` -> `split(":", 1)` | SURVIVED | none |
| ro1 | ro1 | _run_probe NOT LISTED other-call: `applied_ids(exclude, tf)` -> `list(exclude)` | SURVIVED | none |
| ro2 | ro2 | _run_probe NOT LISTED other-call: `_baseline(..., exclude)` -> `{}` | KILLED | 7 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k3] |

Outcomes (counted with `grep -c` on the table): 50 KILLED, 17 SURVIVED, 0 ERROR. All plan rows M1-M10 are KILLED, BASE exit 0 with 31 ids, every row ran the same 31 ids (no IDS CHANGED).

Survivors (a survivor is a finding, not a pass):
- Findings on lines item 146 added (plan gaps; written back to I1, see Deviations):
  - `applied_ids/cmp@+2.1:le` (a02): with `<=`, an id applies to every test file whose path sorts at or after the id's file part. The shipped id would then be named (`; deselected tests/test_pipeline_check.py::...`) on the baseline line of tests/test_realtest.py and tests/test_webull_sandbox.py. Verdicts stay the same (a `--deselect` id from another file matches no node id of this file, and no target starts with it), but the line text is wrong. Nothing kills it: k2's foreign id (`tests/test_mod.py`) sorts after its test file (`tests/test_known.py`), so `<=` is False there too, and the pin checks only `tests/test_mod.py`, which sorts before `tests/test_pipeline_check.py`. A k2 mirror case (a foreign file part that sorts before the test file, e.g. `tests/test_a.py::test_live` on `tests/test_known.py`) would kill it.
  - `_run_probe/opnd@+41.1:drop` (r24): without `problem is None`, `target excluded` replaces a dirty baseline's `exit 1, <counts>` text. The verdict stays ERROR, but 03 step 1e's order (dirty baseline before target excluded) is not pinned: no fixture has both a dirty baseline and an excluded target (k4 and k7 run on a clean baseline). A case such as test_file tests/test_known_bad.py, target `::test_live`, exclude `{"tests/test_known_bad.py::test_live": ...}` (baseline dirty from test_bad) would kill it.
- Equivalent on lines item 146 added:
  - `_run_probe/call@+41.1:lstrip` (r27): every target is a node id starting with `tests/` (the shipped list is pinned whole by test_shipped_probes_well_formed), so `.lstrip()` changes no target.
  - ai1 (maxsplit 1 -> 2): `split("::", n)[0]` is the same text for every n >= 1.
  - ao1 (`split(":", 1)`): the same as `split("::", 1)[0]` for every file part with no `:`; no repo test path has one.
  - ro1 (`ids = list(exclude)` in `_run_probe`): the extra ids are other files' ids. A `--deselect` id `F2::...` matches only node ids that start with `F2::`, so it deselects nothing from this test file, and a target starts with `F2::` only if its file part is F2, which no shipped target has (each target's def is in its own test_file, test_shipped_probes_well_formed). The output is the same.
- On the unchanged line `if rc != 0 or bad:` (b05 `and`, b06 drop `rc != 0`, b08 `<`, b09 `>`, b10 drop `bad`): the line is reached only with `rc in (0, 1)` (the `elif` above), so `rc > 0` is `rc != 0` and `rc < 0` is always False (b08 = b06). For b05/b06/b10, pytest exits 1 exactly when the session counted a failed or errored test, which is what the junit file records as `failed`/`error`, so `rc != 0` and `bad` agree on every 0/1 run and dropping either changes nothing on these fixtures. Pre-existing (item 074), not changed by 146.
- On other unchanged lines of `_run_probe`: r09 and r11 (`.rstrip().endswith`) change nothing for a file name with no trailing space; r10 (`compile(mutated, path, ...)`) is the same because `compile` takes a PathLike filename (measured: `python3 -I -c` on 3.13.18 raised the same SyntaxError msg and line with a `Path`); r12 (`getattr(e, "msg", e)`) is the same because `json.loads` on a str raises JSONDecodeError, which has `.msg` (measured, `JSONDecodeError True`); r16 (drop `not ok`) is the same because when `ok` is False `where` is an error text, and `Path(<error text>)` never equals the absolute `path.resolve()`. r20 (`Path(where) < path.resolve()`) is a real gap on a pre-existing line: case i2's wrong file `pkg/__init__.py` sorts before `pkg/mod.py`, so `<` still reports the error; no fixture has a wrong file that sorts after the probed file. Out of 146's scope (unchanged since 078); named here for I1/A1.

Round-1 check block (`conjuncts.py --check`, item 125), run on this 05 with the table above in place:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline --check work/146/05-build-report.md; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids --check work/146/05-build-report.md; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe --check work/146/05-build-report.md; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
CHECK 32 of 32 listed covered, 0 missing, 0 unknown
exit 0
```

Check 4 (Done line, 03 step 4), from the build checkout on a full clone (`git rev-parse --is-shallow-repository` printed `false`). The orchestrator asked for `--ref HEAD` after the build commit; 04 names `--ref origin/main`; both were run. Lines kept: `ref`, the tests/test_pipeline_check.py baseline line, TOTAL and the exit code (the whole outputs are `/tmp/sp/i2-146-r1-2wacn8vm/probe_head.out` and `/tmp/sp/i2-146-r1-2wacn8vm/probe_main.out`).
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/probe_guardrails.py --ref HEAD; echo "exit $?"   (23:56:52 to 00:14:03 UTC, HEAD = build commit ea74f41)
ref HEAD = ea74f41cf5a27f00668a19a6f48aea2d3722d616
baseline tests/test_pipeline_check.py: 0 failed, 817 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and LOOP LIMIT: 122; RI-018, item 146); 145.6 s
TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error; 1030.2 s
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r1-2wacn8vm/pyc-vp7moy66 python3 scripts/probe_guardrails.py --ref origin/main; echo "exit $?"   (00:16:05 to 00:33:23 UTC)
ref origin/main = bfb46fdcefcfbdffbdaa73e097d6958458c7ae78
baseline tests/test_pipeline_check.py: 0 failed, 817 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (reads the live repo's pipeline state (scripts/check_pipeline.py on HEAD's work/ and logs/, and refs/stash); not a probe target; fails while person-parked item 122 shows I3 FAIL: 122 and LOOP LIMIT: 122; RI-018, item 146); 145.3 s
TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error; 1037.6 s
exit 0
```
origin/main moved from cf59d3b to bfb46fd (the two daily-audit commits); `git diff --stat cf59d3b bfb46fd -- scripts tests ccbot config` printed nothing, so the probed files are cf59d3b's and 03 step 4's prediction applies as written: `0 failed, 817 passed, 0 errors, 0 skipped; deselected tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items (...)` and `TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error`, exit 0. Measured text matches; no Deviation for R3 (item 119). Before 146 the same run gave 5 hold, 5 error (logs/audit/2026-12-05.md). 818 -> 817 is measured (1 deselected, 817 of 817 pass). Info rows (item 082): on both refs `RI-009-037-clash-line` (`recorded 2026-11-20 (078/05): 1 failed, 89 passed (live differs)`, live 2 failed) and `RI-006-082-suite` (`recorded 2026-11-21 (082/05): 5 failed, 299 passed (live differs)`, live 6 failed) show `(live differs)`; both HOLD; information, not findings.

## Test output (round 2, pasted)

### Round 2 build
Send-back: work/146/06-verification.md round 1 (I3 FAIL, a257499), problems 1-3; plan: work/146/04-build-plan.md `## Round 2` (I1, FIT WITH CHANGES, 0775bb8). Branch daily-fixes/2026-12-05, HEAD at round 2 start `0775bb89cd0eff06cfd0f633058f79e44dcb8d4f` (0775bb8, contains ea74f41 and I3's 06). Only tests/test_probe_guardrails.py changes outside work/ and logs/; scripts/probe_guardrails.py is byte-equal to ea74f41 (check 2). Order: this `### Round 2 build` part and the test file in one commit with `scripts/commit_step.py` (0 log lines), then `scripts/mutants.py --ref <that sha>`, then the rest of this section, the full suite and the log line.

Changes (tests/test_probe_guardrails.py, 2 new test ids, 31 -> 33; expected texts are 04 R2-C1's, which I1 traced by hand and I3 measured in Q0):
- R2-C1: `_EXCLUDE_CASES` gains `k9` (probe `_KNOWN`, exclude `{"tests/test_a.py::test_live": "other file"}`, probe line has `ERROR (baseline: exit 1, 1 failed, 2 passed, 0 errors, 0 skipped)`, `deselected` absent from the whole out, exit 1) and `k10` (test_file tests/test_known_bad.py, target `tests/test_known_bad.py::test_live`, exclude `{"tests/test_known_bad.py::test_live": "fixture"}`, probe line has `ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)`, `target excluded` absent from out, exit 1). Both run through the existing parametrized `test_baseline_exclude_cases` (one `main()` call via `_main_x`, `_worktrees(root) == 1`). No new FILES entry; tests/test_a.py is not created.
- R2-C2: `test_baseline_exclude_shipped` gains, after the existing `applied_ids` assertions, `others = {p["test_file"] for p in pg.PROBES} - {"tests/test_pipeline_check.py"}`, `assert len(others) == 4` and `assert all(pg.applied_ids(pg.BASELINE_EXCLUDE, f) == [] for f in sorted(others))`, as written in 04.
- Nothing else changes (no docstring, helper or FILES edit).

File listing (items 123/128), from the repo root before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_probe_guardrails.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
$ git diff --stat
 tests/test_probe_guardrails.py | 8 ++++++++
 1 file changed, 8 insertions(+)
```
1 file changed, made by this round; no listed path from another item. Log field: `1 files changed`.

Environment (RI-015, item 107), pyc dir made by the mkdtemp command inside this round's scratch dir:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph
```

Check 1 (pytest version):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 -m pytest --version
pytest 9.1.1
```

Check 2 (code unchanged), run before the build commit against HEAD 0775bb8 (the commit holds no code change, so the same holds at the build sha; re-run after the commit below):
```
$ git diff --stat ea74f41 HEAD -- scripts/probe_guardrails.py; echo "diff exit $?"
diff exit 0
```

Check 3 (the test file):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 -B -m pytest -q -p no:cacheprovider tests/test_probe_guardrails.py
.................................                                        [100%]
33 passed in 38.29s
```
33 = 22 parent + 11 (k1-k10 and the pin), as 04 check 3 expects.

Missing-data grep (repo root): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`, as in round 1; `git diff --stat HEAD -- ccbot/` printed nothing, so 0 new or changed hits. `git diff -U0 HEAD -- tests/test_probe_guardrails.py | grep -nE "^\+.*(fillna|nan_to_num|or 0|else 0|is not None and|max\(1,|min\(1,|: (float|int) = [0-9]|TODO|FIXME| > | < )"` printed nothing (exit 1). 014 patterns: no dataclass field and no `>`/`<` test added.

Connectivity (round 2): k9 and k10 are rows of the existing `_EXCLUDE_CASES` table, so `test_baseline_exclude_cases` collects them (33 ids above); the R2-C2 assertions sit in the collected pin. Each new row or assertion is aimed at a named mutant (a02, r24; runner below). No new function, file, input or output. The two branches I3 named (a foreign id whose file part sorts before the test file; a dirty baseline with an excluded target) now each end in a pinned result.

`python3 scripts/check_pipeline.py` before the build commit (exit 1): `122: I3 FAIL (FULL; sent back to I2, ...)`, `146: I3 FAIL (FULL; sent back to I1, needs a later PASS round in 06 (item 071))`, `I3 FAIL: 122, 146`, `LOOP LIMIT: 122 (round 4: ...)`, `UNTRACKED CHANGE: none`. 146's line is the expected send-back state (item 071), not a defect of this build.

Bytecode guard for the mutant run (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph
```

Check 4 (mutants), run after the build commit `0ddae7faad1ba783ef3732e9ea470d28567a9906` (0ddae7f: tests/test_probe_guardrails.py and this file's `### Round 2 build` part, made with commit_step.py, 0 log lines; items 053/124). Runner: `scripts/mutants.py` from the checkout (`git diff --stat HEAD -- scripts/mutants.py` printed nothing at 0ddae7f). It makes its own detached worktree in a TemporaryDirectory under `/tmp/sp/i2-146-r2-z57mti9p/mut` and its own pyc prefix per run (its `ENV True` lines). Rows file `/tmp/sp/i2-146-r2-z57mti9p/gen/rows.json` and cell file `/tmp/sp/i2-146-r2-z57mti9p/gen/meta.json`: round 1's files (`/tmp/sp/i2-146-r1-2wacn8vm/gen/`, read only, copied unchanged), and round 1's generator `gen_rows.py` (copied) re-run on this checkout printed `rows 67` (it exits 1 unless each anchor occurs exactly once in scripts/probe_guardrails.py) and wrote files byte-equal to the copies (`cmp`: SAME). Every round 1 row is re-run at the new sha: the 48 conjunct key rows, M1-M10 and the 9 NOT LISTED hand rows. Selection: tests/test_probe_guardrails.py only (`--paths`). Command (01:14:23 to 01:53:29 UTC): `(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/mutants.py --ref 0ddae7f --rows /tmp/sp/i2-146-r2-z57mti9p/gen/rows.json --paths tests/test_probe_guardrails.py --scratch /tmp/sp/i2-146-r2-z57mti9p/mut --timeout 300)`, exit 0 (the last line, `mutants exit 0`, is my `echo` of the exit code). The table's Outcome and Failed cells are copied from the runner output by `/tmp/sp/i2-146-r2-z57mti9p/gen/mktable.py` (round 1's, copied unchanged). Whole runner output:
```
REF 0ddae7f = 0ddae7faad1ba783ef3732e9ea470d28567a9906
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 0ddae7faad1b:pyproject.toml
FILE scripts/probe_guardrails.py sha256 bb0702571f0fa3f73506004cada22854b10f70d9b32ab633a164dfec8575822e == 0ddae7faad1b:scripts/probe_guardrails.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 0ddae7faad1b:tests/conftest.py
FILE tests/test_probe_guardrails.py sha256 afd1474bd16ba3173dbadb05cebe3bc22d0afb979e9837a4c5482593da994a22 == 0ddae7faad1b:tests/test_probe_guardrails.py
CLEAN 0 lines
SELECT tests/test_probe_guardrails.py
ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-base-_csxqg4l
BASE exit 0 | 33 ids | 0ddae7faad1b | 33 passed, 0 skipped
b01 KILLED | 18 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-0-4myo2mwn
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b02 KILLED | 17 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-1-lgoyoew3
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b03 KILLED | 9 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-2-ei8qxzou
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b04 KILLED | 12 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-3-zpw4vove
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b05 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-4-vqfjxa9f
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b06 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-5-nmfe1lx3
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b07 KILLED | 12 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-6-vz6hielv
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b08 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-7-3u1da3sa
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b09 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-8-u6l0plj1
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b10 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-9-1b3hrb6q
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b11 KILLED | 5 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-10-gutmw1re
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b12 KILLED | 12 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-11-rqgjzipg
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
b13 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-12-m8x85awu
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a01 KILLED | 11 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-13-a5qmq28q
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a02 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-14-lvvnid13
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
a03 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-15-kelr31ws
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r01 KILLED | 19 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-16-_1imgupc
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_recorded_without_live_results_is_na
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r02 KILLED | 18 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-17-epm5si9n
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r03 KILLED | 19 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-18-r4fgjyag
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_recorded_without_live_results_is_na
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r04 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-19-62xef01i
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r05 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-20-o8uqosr2
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_without_live_results_is_na
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r06 KILLED | 18 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-21-37beyaud
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r07 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-22-jkds2m8h
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r08 KILLED | 18 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-23-e6zfnu_1
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r09 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-24-9_nzweuu
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r10 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-25-1z54kocb
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r11 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-26-ciyo9aub
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r12 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-27-ogxsr4z8
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r13 KILLED | 17 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-28-wwpdhiia
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r14 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-29-qkgg80ne
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r15 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-30-261be6xr
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r16 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-31-eve37sjw
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r17 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-32-x12vmuzr
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r18 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-33-42zi6mz2
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r19 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-34-5svdt2vy
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r20 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-35-fy2ru3ey
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r21 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-36-zabstqwq
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r22 KILLED | 18 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-37-ee7lgbse
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r23 KILLED | 10 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-38-j4084v8v
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r24 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-39-5q12ha3s
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r25 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-40-gkw7_hz3
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r26 KILLED | 9 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-41-59e6_wlv
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r27 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-42-2tugrsx1
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r28 KILLED | 7 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-43-sljid0g7
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r29 KILLED | 9 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-44-5pd7mwjq
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r30 KILLED | 9 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-45-nbx3qxeq
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r31 KILLED | 18 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-46-fplmpmab
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
    FAILED tests.test_probe_guardrails::test_timeout
    FAILED tests.test_probe_guardrails::test_unrestored_worktree_stops
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
r32 KILLED | 8 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-47-f8_unhck
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_holds_exits_0
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_differs_is_marked
    FAILED tests.test_probe_guardrails::test_recorded_failed_count_same_is_not_marked
    FAILED tests.test_probe_guardrails::test_recorded_with_trailing_text_is_unreadable
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M1 KILLED | 6 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-48-3rimuz1y
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M2 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-49-hnqfovw4
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M3 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-50-_1rs4q9_
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M4 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-51-ztkifd2k
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M5 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-52-k1xux6f8
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M6 KILLED | 7 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-53-i9htltqo
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
    FAILED tests.test_probe_guardrails::test_mixed_run_reports_every_probe
    FAILED tests.test_probe_guardrails::test_skip_entry_and_json_cases
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M7 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-54-pkqzakpu
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M8 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-55-gnqb2rxu
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M9 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-56-57p86n5l
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
M10 KILLED | 6 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-57-xks61roq
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bo1 KILLED | 2 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-58-thveyp4r
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k2]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k9]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bo2 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-59-q35m_4ge
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bs1 KILLED | 3 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-60-sjdx7_r4
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
bi1 KILLED | 1 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-61-aqz6jqyi
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
as1 KILLED | 9 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-62-j7m9lvk1
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_shipped
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ai1 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-63-rjkfq7za
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ao1 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-64-vfnau798
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ro1 SURVIVED | 0 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-65-necq6t8h
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ro2 KILLED | 8 failed of 33 ids | ENV True /tmp/sp/i2-146-r2-z57mti9p/mut/tmp_9sp0us_/pyc-66-9cyikbnd
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k10]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k1]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k3]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k4]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k5]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k6]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k7]
    FAILED tests.test_probe_guardrails::test_baseline_exclude_cases[k8]
RESTORED scripts/probe_guardrails.py sha256 bb0702571f0f
ROWS 67
mutants exit 0
```

Mutant base: 33 ids at 0ddae7faad1b
Mutant rows: 67

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| _baseline/test@+6.1:negate | b01 | `if timed_out:` -> `if not timed_out:` | KILLED | 18 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _baseline/cmp@+8.1:in | b02 | `rc not in (0, 1)` -> `in` | KILLED | 17 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _baseline/cmp@+15.1:is | b03 | `if results is not None:` -> `is None` | KILLED | 9 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k2] |
| _baseline/cmp@+16.1:not-in | b04 | `s in ("failed", "error")` -> `not in` | KILLED | 12 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/or@+17.1:swap | b05 | `rc != 0 or bad` -> `and` | SURVIVED | none |
| _baseline/opnd@+17.1:drop | b06 | drop `rc != 0` | SURVIVED | none |
| _baseline/cmp@+17.1:eq | b07 | `rc != 0` -> `==` | KILLED | 12 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/cmp@+17.1:lt | b08 | `rc != 0` -> `<` | SURVIVED | none |
| _baseline/cmp@+17.1:gt | b09 | `rc != 0` -> `>` | SURVIVED | none |
| _baseline/opnd@+17.2:drop | b10 | drop `bad` | SURVIVED | none |
| _baseline/cmp@+20.1:not-in | b11 | `junit_key(i) in results` -> `not in` | KILLED | 5 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/test@+21.1:negate | b12 | `if ran:` -> `if not ran:` | KILLED | 12 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k4] |
| _baseline/cmp@+23.1:is | b13 | `shown` IfExp `results is not None` -> `is None` | KILLED | test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k7], test_baseline_exclude_cases[k8] |
| applied_ids/cmp@+2.1:ne | a01 | `== test_file` -> `!=` | KILLED | 11 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| applied_ids/cmp@+2.1:le | a02 | `== test_file` -> `<=` | KILLED | test_baseline_exclude_cases[k9], test_baseline_exclude_shipped |
| applied_ids/cmp@+2.1:ge | a03 | `== test_file` -> `>=` | KILLED | test_baseline_exclude_cases[k2], test_baseline_exclude_shipped |
| _run_probe/test@+2.1:negate | r01 | `if p.get("module"):` (code text) -> `if not` | KILLED | 19 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/not@+7.1:drop | r02 | `if not path.is_file()` -> `if path.is_file()` | KILLED | 18 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/cmp@+12.1:eq | r03 | `count != 1` -> `==` | KILLED | 19 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/cmp@+12.1:lt | r04 | `count != 1` -> `<` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/cmp@+12.1:gt | r05 | `count != 1` -> `>` | KILLED | test_mixed_run_reports_every_probe, test_recorded_without_live_results_is_na |
| _run_probe/cmp@+15.1:ne | r06 | `mutated == text` -> `!=` | KILLED | 18 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/cmp@+15.1:le | r07 | `mutated == text` -> `<=` | KILLED | test_mixed_run_reports_every_probe, test_skip_entry_and_json_cases |
| _run_probe/cmp@+15.1:ge | r08 | `mutated == text` -> `>=` | KILLED | 18 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/call@+17.1:rstrip | r09 | `p["file"].endswith(".py")` -> `.rstrip().endswith` | SURVIVED | none |
| _run_probe/call@+19.1:drop | r10 | `str(path)` -> `path` | SURVIVED | none |
| _run_probe/call@+22.1:rstrip | r11 | `p["file"].endswith(".json")` -> `.rstrip().endswith` | SURVIVED | none |
| _run_probe/call@+26.1:drop | r12 | `str(e)` -> `e` | SURVIVED | none |
| _run_probe/test@+28.1:negate | r13 | `if p.get("module"):` (code check) -> `if not` | KILLED | 17 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/cmp@+30.1:in | r14 | `mkey not in modules` -> `in` | KILLED | test_holds_exits_0, test_mixed_run_reports_every_probe |
| _run_probe/or@+33.1:swap | r15 | `not ok or ...` -> `and` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/opnd@+33.1:drop | r16 | drop `not ok` | SURVIVED | none |
| _run_probe/not@+33.1:drop | r17 | `not ok` -> `ok` | KILLED | test_holds_exits_0, test_mixed_run_reports_every_probe |
| _run_probe/opnd@+33.2:drop | r18 | drop `Path(where) != path.resolve()` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/cmp@+33.1:eq | r19 | `Path(where) != ...` -> `==` | KILLED | test_holds_exits_0, test_mixed_run_reports_every_probe |
| _run_probe/cmp@+33.1:lt | r20 | `Path(where) != ...` -> `<` | SURVIVED | none |
| _run_probe/cmp@+33.1:gt | r21 | `Path(where) != ...` -> `>` | KILLED | test_mixed_run_reports_every_probe |
| _run_probe/cmp@+38.1:in | r22 | `tf not in baselines` -> `in` | KILLED | 18 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/and@+41.1:swap | r23 | `problem is None and any(...)` -> `or` | KILLED | 10 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/opnd@+41.1:drop | r24 | drop `problem is None` | KILLED | test_baseline_exclude_cases[k10] |
| _run_probe/cmp@+41.1:is-not | r25 | `problem is None` -> `is not None` (target excluded line) | KILLED | test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k4], test_baseline_exclude_cases[k7] |
| _run_probe/opnd@+41.2:drop | r26 | drop `any(...startswith...)` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/call@+41.1:lstrip | r27 | `p["target"].startswith(i)` -> `.lstrip().startswith` | SURVIVED | none |
| _run_probe/cmp@+43.1:is-not | r28 | `if problem is None:` (status block) -> `is not None` | KILLED | 7 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k4] |
| _run_probe/cmp@+45.1:is-not | r29 | `status is None` -> `is not None` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/cmp@+47.1:eq | r30 | `status != "passed"` -> `==` | KILLED | 9 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| _run_probe/cmp@+49.1:is | r31 | `if problem is not None:` (return) -> `is None` | KILLED | 18 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| _run_probe/test@+57.1:negate | r32 | classify IfExp `if timed_out` -> `if not timed_out` | KILLED | 8 ids, first test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k8] |
| M1 | M1 | no --deselect on the command line | KILLED | 6 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| M2 | M2 | applied_ids returns every id | KILLED | test_baseline_exclude_cases[k2], test_baseline_exclude_cases[k9], test_baseline_exclude_shipped |
| M3 | M3 | mutant run without deselect | KILLED | test_baseline_exclude_cases[k1] |
| M4 | M4 | no `target excluded` check | KILLED | test_baseline_exclude_cases[k4], test_baseline_exclude_cases[k7] |
| M5 | M5 | target excluded by equality, not startswith | KILLED | test_baseline_exclude_cases[k7] |
| M6 | M6 | no dirty-baseline check | KILLED | 7 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k2] |
| M7 | M7 | no `excluded id ran` check | KILLED | test_baseline_exclude_cases[k6] |
| M8 | M8 | extra shipped entry | KILLED | test_baseline_exclude_shipped |
| M9 | M9 | baseline line names no deselected id | KILLED | test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k7], test_baseline_exclude_cases[k8] |
| M10 | M10 | baseline run without deselect | KILLED | 6 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| bo1 | bo1 | _baseline NOT LISTED other-call: `applied_ids(exclude, test_file)` -> `list(exclude)` | KILLED | test_baseline_exclude_cases[k2], test_baseline_exclude_cases[k9] |
| bo2 | bo2 | _baseline NOT LISTED other-call: `junit_key(i)` -> `i` | KILLED | test_baseline_exclude_cases[k6] |
| bs1 | bs1 | _baseline NOT LISTED subscript: `exclude[i]` -> `i` | KILLED | test_baseline_exclude_cases[k1], test_baseline_exclude_cases[k7], test_baseline_exclude_cases[k8] |
| bi1 | bi1 | _baseline NOT LISTED int-constant: `ran[0]` -> `ran[1]` | KILLED | test_baseline_exclude_cases[k6] |
| as1 | as1 | applied_ids NOT LISTED subscript: `[0]` -> `[-1]` | KILLED | 9 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |
| ai1 | ai1 | applied_ids NOT LISTED int-constant: maxsplit `1` -> `2` | SURVIVED | none |
| ao1 | ao1 | applied_ids NOT LISTED other-call: `split("::", 1)` -> `split(":", 1)` | SURVIVED | none |
| ro1 | ro1 | _run_probe NOT LISTED other-call: `applied_ids(exclude, tf)` -> `list(exclude)` | SURVIVED | none |
| ro2 | ro2 | _run_probe NOT LISTED other-call: `_baseline(..., exclude)` -> `{}` | KILLED | 8 ids, first test_baseline_exclude_cases[k10], test_baseline_exclude_cases[k1] |

Outcomes (counted with `grep -c` on the table): 52 KILLED, 15 SURVIVED, 0 ERROR. BASE exit 0 with 33 ids, and every row ran the same 33 ids (`grep -c "IDS CHANGED"` on the runner output printed 0). Against round 1's table (script compare of the Outcome cells, matched by runner id): only a02 and r24 changed, both SURVIVED -> KILLED; every other row has its round 1 outcome. M1-M10 all KILLED.
- a02 (`applied_ids/cmp@+2.1:le`) KILLED, failing test_baseline_exclude_cases[k9] and test_baseline_exclude_shipped (R2-C2), as 04 check 4 expects.
- r24 (`_run_probe/opnd@+41.1:drop`) KILLED, failing test_baseline_exclude_cases[k10], as 04 expects.
- a03 (`applied_ids/cmp@+2.1:ge`) still KILLED (k2 and test_baseline_exclude_shipped; the pin already failed it in round 1 through the `tests/test_mod.py` assertion, and R2-C2 adds tests/test_diff_reports.py and tests/test_missing_inputs.py).
- r25 now also fails k10 (3 ids), M2 now also fails k9 (3 ids); outcome unchanged.

Survivors and their status (R2-C3). Each SURVIVED row keeps its runner Outcome. Of the 12 SURVIVED key rows, 11 get a column-0 `equivalent:` line below; the reasons are stated for every input the code can get at that line, not for these fixtures (two limits are put to I3 in Deviations, round 2). The one stated exception is `_run_probe/cmp@+33.1:lt` (r20): not equivalent, a real gap on a line unchanged since 078 (a wrong module file that sorts after the probed file would pass as the right one), outside 146's scope (03 Not in scope; the person's rule of 2026-12-04 against self-made follow-ups); it gets no `equivalent:` line and is named here for A1. The hand rows ai1, ao1 and ro1 are NOT LISTED rows, not printed keys, so the column-0 rule does not apply; their reasons:
- ai1 (maxsplit 1 -> 2): `split("::", n)[0]` is the same text for every n >= 1.
- ao1 (`split(":", 1)`): the same as `split("::", 1)[0]` for every file part with no `:`; no repo test path has one.
- ro1 (`ids = list(exclude)` in `_run_probe`): the extra ids are other files' ids. A `--deselect` id `F2::...` matches only node ids that start with `F2::`, so it deselects nothing from this test file, and a target starts with `F2::` only if its file part is F2, which no shipped target has. I3's note (06 round 1): this holds only for ids that hold `::` and a full file part, and the shipped dict is pinned whole by test_baseline_exclude_shipped.

equivalent: _run_probe/call@+41.1:lstrip `.lstrip()` changes only a target with leading whitespace. Outside tests the code gets its probes only from PROBES (main's default; the CLI has no probe option, and probes are this script's constant, not read from the ref), and test_shipped_probes_well_formed pins the 10 targets whole, each starting with `tests/`; a pytest node id never starts with whitespace.
equivalent: _baseline/or@+17.1:swap the line is inside `if results is not None:`, reached only from the `else:` after `elif rc not in (0, 1)`, so rc is 0 or 1 there. pytest exits 1 exactly when a collected test failed or errored, and the junit file records each such test as `failed`/`error` (read_junit), so `rc != 0` and `bad` are both true or both false on every such run, and `or`/`and` agree.
equivalent: _baseline/opnd@+17.1:drop same as _baseline/or@+17.1:swap: rc is 0 or 1 on this line and `rc != 0` is true exactly when `bad` is non-zero, so `if bad:` takes the same branch as `if rc != 0 or bad:`.
equivalent: _baseline/cmp@+17.1:lt rc is 0 or 1 on this line (the `elif rc not in (0, 1)` above), so `rc < 0` is always False and the test reduces to `if bad:`, the same as _baseline/opnd@+17.1:drop (equivalent for the reason given there).
equivalent: _baseline/cmp@+17.1:gt rc is 0 or 1 on this line (the `elif rc not in (0, 1)` above), and for those two values `rc > 0` and `rc != 0` are the same.
equivalent: _baseline/opnd@+17.2:drop same as _baseline/or@+17.1:swap: rc is 0 or 1 on this line and `bad` is non-zero exactly when rc is 1, so `if rc != 0:` takes the same branch as `if rc != 0 or bad:`.
equivalent: _run_probe/call@+17.1:rstrip `.rstrip()` changes the result only for a file name ending in `.py` plus trailing whitespace. p["file"] comes only from PROBES outside tests (this script's constant; no CLI option), and none of its 10 file names ends in whitespace (each is opened by test_shipped_probes_well_formed and ends in `.py` or `.json`).
equivalent: _run_probe/call@+19.1:drop compile() takes a path-like filename (converted with os.fspath), and the filename only fills SyntaxError.filename, which the code does not print; msg and lineno are the same (measured on 3.11.18, 3.12.3 and 3.13.18: `invalid syntax 1` for both a str and a Path).
equivalent: _run_probe/call@+22.1:rstrip same as _run_probe/call@+17.1:rstrip for `.json`: no PROBES file name ends in whitespace, and probes come only from PROBES outside tests.
equivalent: _run_probe/call@+26.1:drop `json.loads` on a str (mutated is always a str here) raises only JSONDecodeError among ValueErrors, and JSONDecodeError always has `.msg`, so getattr never returns its default (measured: `JSONDecodeError True` on 3.11.18, 3.12.3 and 3.13.18).
equivalent: _run_probe/opnd@+33.1:drop when ok is False, where is `import timeout <n> s`, `import exit <rc>` or the last stderr line of a failed import (module_file); a failed import that ends in a Python traceback has `<Exception>[: <msg>]` as its last stderr line (the one limit, a module that prints to stderr and exits with no traceback, is put to I3 in Deviations, round 2); none of these is an absolute path, and `Path(<relative text>)` never equals the absolute `path.resolve()`, so `Path(where) != path.resolve()` is True whenever `not ok` is.

Check 5 (Compound checks, item 125), run on this 05 with the round 2 table and the 11 `equivalent:` lines above in place. `--check` reads only this last `## Test output` section (item 133). As a cross-check in a scratch copy (`/tmp/sp/i2-146-r2-z57mti9p/05_norows.md`, this 05 with the 11 SURVIVED rows of the `equivalent:` keys removed from this section), `--check` still printed `CHECK 13 of 13 listed covered, 0 missing, 0 unknown` for `_baseline` and `CHECK 32 of 32 listed covered, 0 missing, 0 unknown` for `_run_probe`, so each `equivalent:` line parses as covering its key on its own.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
exit 0

$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/conjuncts.py scripts/probe_guardrails.py _baseline --check work/146/05-build-report.md; echo "exit $?"
_baseline/test@+6.1:negate timed_out
_baseline/cmp@+8.1:in rc not in (0, 1)
_baseline/cmp@+15.1:is results is not None
_baseline/cmp@+16.1:not-in s in ("failed", "error")
_baseline/or@+17.1:swap rc != 0 or bad
_baseline/opnd@+17.1:drop rc != 0
_baseline/cmp@+17.1:eq rc != 0
_baseline/cmp@+17.1:lt rc != 0
_baseline/cmp@+17.1:gt rc != 0
_baseline/opnd@+17.2:drop bad
_baseline/cmp@+20.1:not-in junit_key(i) in results
_baseline/test@+21.1:negate ran
_baseline/cmp@+23.1:is results is not None
NOT LISTED other-call 12
NOT LISTED subscript 2
NOT LISTED binop 1
NOT LISTED augassign 0
NOT LISTED int-constant 5
CONJUNCTS 13
CHECK 13 of 13 listed covered, 0 missing, 0 unknown
exit 0

$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
exit 0

$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/conjuncts.py scripts/probe_guardrails.py applied_ids --check work/146/05-build-report.md; echo "exit $?"
applied_ids/cmp@+2.1:ne i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:le i.split("::", 1)[0] == test_file
applied_ids/cmp@+2.1:ge i.split("::", 1)[0] == test_file
NOT LISTED other-call 1
NOT LISTED subscript 1
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 3
CHECK 3 of 3 listed covered, 0 missing, 0 unknown
exit 0

$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
exit 0

$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 scripts/conjuncts.py scripts/probe_guardrails.py _run_probe --check work/146/05-build-report.md; echo "exit $?"
_run_probe/test@+2.1:negate p.get("module")
_run_probe/not@+7.1:drop not path.is_file()
_run_probe/cmp@+12.1:eq count != 1
_run_probe/cmp@+12.1:lt count != 1
_run_probe/cmp@+12.1:gt count != 1
_run_probe/cmp@+15.1:ne mutated == text
_run_probe/cmp@+15.1:le mutated == text
_run_probe/cmp@+15.1:ge mutated == text
_run_probe/call@+17.1:rstrip p["file"].endswith(".py")
_run_probe/call@+19.1:drop str(path)
_run_probe/call@+22.1:rstrip p["file"].endswith(".json")
_run_probe/call@+26.1:drop str(e)
_run_probe/test@+28.1:negate p.get("module")
_run_probe/cmp@+30.1:in mkey not in modules
_run_probe/or@+33.1:swap not ok or Path(where) != path.resolve()
_run_probe/opnd@+33.1:drop not ok
_run_probe/not@+33.1:drop not ok
_run_probe/opnd@+33.2:drop Path(where) != path.resolve()
_run_probe/cmp@+33.1:eq Path(where) != path.resolve()
_run_probe/cmp@+33.1:lt Path(where) != path.resolve()
_run_probe/cmp@+33.1:gt Path(where) != path.resolve()
_run_probe/cmp@+38.1:in tf not in baselines
_run_probe/and@+41.1:swap problem is None and any(p["target"].startswith(i) for i in ids)
_run_probe/opnd@+41.1:drop problem is None
_run_probe/cmp@+41.1:is-not problem is None
_run_probe/opnd@+41.2:drop any(p["target"].startswith(i) for i in ids)
_run_probe/call@+41.1:lstrip p["target"].startswith(i)
_run_probe/cmp@+43.1:is-not problem is None
_run_probe/cmp@+45.1:is-not status is None
_run_probe/cmp@+47.1:eq status != "passed"
_run_probe/cmp@+49.1:is problem is not None
_run_probe/test@+57.1:negate timed_out
NOT LISTED other-call 25
NOT LISTED subscript 21
NOT LISTED binop 2
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 32
CHECK 32 of 32 listed covered, 0 missing, 0 unknown
exit 0
```

Check 2 at the build sha (code unchanged):
```
$ git diff --stat ea74f41 0ddae7f -- scripts/probe_guardrails.py; echo "diff exit $?"
diff exit 0
```
The runner's FILE line above gives the same sha256 for scripts/probe_guardrails.py (`bb0702571f0f...`) as round 1's at ea74f41.

Check 6 (Done line): not re-run, as 04 round 2 check 6 says, because check 2 printed nothing: the probe reads scripts/probe_guardrails.py, which is byte-equal to ea74f41. The last measured result stands: `TOTAL: 10 probes, 10 hold, 0 not held, 0 anchor missing, 0 error`, exit 0, on `--ref HEAD` (ea74f41) and `--ref origin/main` (bfb46fd) in round 1 above, and I3's 06 round 1 measured 10 of 10 hold at 87201dc.

Check 7 (full suite), run from the repo root at 0ddae7f plus this file's uncommitted round 2 text (01:53:51 to 01:59:27 UTC). Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph python3 -m pytest -q`; tail of the output (the dot lines above it carry one `s` and one `F`; the whole output is `/tmp/sp/i2-146-r2-z57mti9p/suite.out`):
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1674 passed, 1 skipped in 335.09s (0:05:35)
```
Suite: 1 failed, 1674 passed, 1 skipped in 335.09s (0:05:35)

1674 = 1663 (cf59d3b's parent count, as 04 check 7 states) + 11 new ids (k1-k10 and the pin). tests/test_mutants.py passes. The one failure is `test_repo_pipeline_has_no_skipped_items` (item 122 parked). Its listing names `122: I3 FAIL`, `146: I3 FAIL (FULL; sent back to I1, ...)`, `I3 FAIL: 122, 146` and `LOOP LIMIT: 122` (items sent back; expected, item 071), `STUCK: 140, 141, 142, 143, 144, 145` (items opened 2026-11-30 with request.md only, not made by this round) and `INCOMPLETE: 146 (05 has no 'Suite:' line (item 082))`, because round 1's `Suite:` line was moved into a fence in the build commit and this round's line is written here; none is a defect of this build.

Check 8 (`python3 scripts/check_pipeline.py`, after this section was written and before the I2 log line; exit 1). Lines for 146 and the summary lines that name it or are not `none`:
```
146: I3 FAIL (FULL; sent back to I1, needs a later PASS round in 06 (item 071))
I3 FAIL: 122, 146
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 146 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1674 passed, 1 skipped in 335.09s (0:05:35)' vs '1 failed, 1672 passed, 1 skipped in 342.33s (0:05:42)')
UNTRACKED CHANGE: none
STASH: none
```
`146: I3 FAIL` stays until I3 logs a PASS round (item 071); the INCOMPLETE line is cleared by the round 2 I2 log line written right after this file (the next command).

Changed-file count at the end of round 2 (after the build commit 0ddae7f, before the log commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
It prints 0 because this round's one code file is already in the build commit 0ddae7f (items 053/124). The round's count is the one printed before that commit (`1`, tests/test_probe_guardrails.py, in `### Round 2 build`); the log field uses it, as round 1 did.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat` lists only scripts/probe_guardrails.py and tests/test_probe_guardrails.py; neither is in TRIGGER or TRIGGER_DIRS)

## Deviations from plan
- Code and tests: none. Every planned line was built as written in 04 Files 1-2 (no wording change); all ten M-row anchors were unique at ea74f41 and none was lengthened.
- Check 4 was run on `--ref origin/main` (04) and on `--ref HEAD` (the orchestrator's request); both are pasted above, with the same baseline and TOTAL lines.
- Plan gap, written back to I1 (not fixed here: the agent rule says stop and write it back, never improvise). 04 Guardrail tests asks that each conjunct key have a row "with the fixture it fails". Two keys on lines item 146 added fail no fixture:
  1. `applied_ids/cmp@+2.1:le` (a02 SURVIVED): no case has a foreign id whose file part sorts before the probe's test file. Suggested case for I1: k2 mirror, e.g. exclude `{"tests/test_a.py::test_live": "other file"}` on `tests/test_known.py`; expected: the baseline line has no `deselected`, `ERROR (baseline: exit 1, 1 failed, 2 passed, 0 errors, 0 skipped)`, exit 1.
  2. `_run_probe/opnd@+41.1:drop` (r24 SURVIVED): 03 step 1e's order (dirty baseline before `target excluded`) has no fixture. Suggested case for I1: test_file `tests/test_known_bad.py`, target `tests/test_known_bad.py::test_live`, exclude `{"tests/test_known_bad.py::test_live": "fixture"}`; expected `ERROR (baseline: exit 1, 1 failed, 1 passed, 0 errors, 0 skipped)` (dirty from test_bad), not `target excluded`, exit 1.
  Neither changes a verdict (both mutants leave every probe's HOLDS/ERROR word the same); each changes printed text only. Separately, r20 (`Path(where) < path.resolve()`) survives on a pre-existing, unchanged line (item 078), outside 146's scope; named for I1/A1, no action taken.
- Round 2 (I2, 2026-12-06): code and tests, none. tests/test_probe_guardrails.py has exactly 04 round 2's R2-C1 rows (k9, k10) and R2-C2 assertions; scripts/probe_guardrails.py is byte-equal to ea74f41. Every mutant outcome is as 04 round 2 expects (a02, r24 KILLED; the other 65 as in round 1).
- Round 2, two limits on the `equivalent:` reasons, put to I3 (not acted on; R2-C3 leaves the equivalence judgment to I2 and names these keys, so I wrote the lines):
  1. b05, b06, b08 and b10 (`if rc != 0 or bad:`) rest on pytest's exit-code contract (exit 1 exactly when a collected test failed or errored), as 04 R2-C3 asks. A ref whose conftest rewrites `session.exitstatus` (exit 1 with every junit testcase passed, or exit 0 with one failed) would break it: then b06/b08 (rc 1, bad 0) or b10 (rc 0, bad > 0) would read a dirty baseline as clean. No conftest in this repo does that (`grep -rn "exitstatus" tests/conftest.py` prints nothing); the probe can be run on any ref, so this is a stated assumption, not a property of the code.
  2. r16 (drop `not ok`) rests on a failed import's last stderr line not being the absolute resolved path of the probed file. A module under test that writes exactly that path as its last stderr line and then exits non-zero would make the mutant accept a failed import as the right file. A Python traceback's last line is always `<Exception>[: <msg>]`, so only a module that prints to stderr and exits without a traceback can do this.
  If I3 judges either limit enough to make the key not equivalent, the key becomes a named gap like r20 (R2-C3), on unchanged lines outside 146's scope.
- Round 2, r20 (`_run_probe/cmp@+33.1:lt`) stays SURVIVED with no `equivalent:` line: the one stated exception (04 R2-C3), out of scope, named for A1.

Changed-file count at the end of the round (after the build commit ea74f41, before the log commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
It prints 0 because this round's two code files are already in the build commit ea74f41 (items 053/124: code is committed together with 05 before the mutants run). The round's count is the one printed before that commit (`2`, in Changes made: scripts/probe_guardrails.py and tests/test_probe_guardrails.py); the log field uses it, as items 134-139 did.

## Recurring issues checked
Read logs/recurring-issues.md before the build; checked this output against each open or ESCALATED entry (and the GUARDED ones 04 names):
- RI-001 (ESCALATED): the file-part filter count (5 of 10 shipped probes) is pinned by test_baseline_exclude_shipped; 818 -> 817 measured in check 4; 0 of 10 targets excluded pinned by the startswith check.
- RI-002 (GUARDED): no value defaulted; unknowns are named ERRORs (k4, k6, k7), k8 states only what was passed; missing-data grep above.
- RI-006 (GUARDED): `Mutant rows: 67` and `Mutant base: 31 ids at ea74f41cf5a2` copied from the fenced ROWS and BASE lines; outcome counts from `grep -c` on the table.
- RI-007 (GUARDED): code committed with 05 (ea74f41); check_pipeline `UNTRACKED CHANGE: none`.
- RI-009 (GUARDED): every probe and mutant ran in worktrees under /tmp (my scratch dir, or the scripts' TemporaryDirectory); no edit in the main checkout; no `git stash`; `_worktrees == 1` in every k case.
- RI-010 (GUARDED): the log line is written with `check_pipeline.py --log`.
- RI-012 (GUARDED): whole-dict equality in the pin; the ran-check is by junit key, not text.
- RI-014 (OPEN): check 4 ran on a full clone (`is-shallow-repository` = false).
- RI-015 (GUARDED): every pytest/probe/mutant command carried PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX=<scratch>/pyc-vp7moy66; the `True <pyc dir>` line is pasted above the mutant results.
- RI-016 (OPEN): mutants ran through scripts/mutants.py at ea74f41 (FILE hashes equal to the commit, CLEAN 0 lines, BASE exit 0, 31 ids on every row).
- RI-017 (OPEN): this 05 adds no HTML comment; no edit to logs/recurring-issues.md, templates/ or .claude/.
Round 1 status (superseded by the line below): built (scripts/probe_guardrails.py BASELINE_EXCLUDE + tests); Done line 10 hold on HEAD and origin/main; M1-M10 KILLED; 2 key survivors on new lines (a02, r24) written back to I1; A1 decides GUARDED.

Round 2 (re-read logs/recurring-issues.md on 2026-12-06 before the build; checked against each OPEN or ESCALATED entry and the GUARDED ones 04 round 2 names):
- RI-001 (ESCALATED): the filter edge has a dated non-zero count on real data, pinned by R2-C2 (`len(others) == 4`; a02 and a03 each fail test_baseline_exclude_shipped); fixture counts for k9/k10 are 04's hand traces, and the run matched them (33 passed).
- RI-002 (GUARDED): nothing defaulted: k9 shows a foreign id never becomes a `deselected` claim, k10 shows a dirty baseline is never relabelled `target excluded`; missing-data grep 38 under ccbot/, 0 new.
- RI-006 (GUARDED): `Mutant base: 33 ids at 0ddae7faad1b` and `Mutant rows: 67` copied by a script from the fenced BASE and ROWS lines; outcome counts by `grep -c` on the table; the `Suite:` line is pytest's last line as printed.
- RI-007 (GUARDED): the code change was committed together with 05 (0ddae7f) before the mutants ran; `UNTRACKED CHANGE: none`.
- RI-009 (GUARDED): mutants ran in the runner's worktree under my scratch dir; no edit in the main checkout outside the build; no `git stash`.
- RI-010 (GUARDED): the log line is written with `check_pipeline.py --log`.
- RI-012 (GUARDED): k9 is the negative with the same test name `test_live` under another file part that sorts before; classification stays by exact file part.
- RI-014 (OPEN): no Done-line re-run was needed (check 2 empty); the repo is a full clone (`git rev-parse --is-shallow-repository` printed `false`).
- RI-015 (GUARDED): every pytest, conjuncts and mutant command carried PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX=/tmp/sp/i2-146-r2-z57mti9p/pyc-7k5t4rph; the `True <pyc dir>` line is pasted above the mutant results.
- RI-016 (OPEN): mutants ran through scripts/mutants.py at 0ddae7f (FILE hashes equal to the commit, CLEAN 0 lines, BASE exit 0, 33 ids on every row).
- RI-017 (OPEN): no HTML comment added; no edit to logs/recurring-issues.md, templates/ or .claude/.
- RI-018 (OPEN, this item): the two unpinned new lines I3 named (a02, r24) are now KILLED.
RI-018: built (scripts/probe_guardrails.py BASELINE_EXCLUDE + tests, round 1); round 2 pins a02 (k9, R2-C2) and r24 (k10), both KILLED; M1-M10 KILLED; Done line 10 hold (round 1, code unchanged since); A1 decides GUARDED.
