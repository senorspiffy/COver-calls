# 05 Build report - 146
Scratch dir: /tmp/sp/i2-146-r1-2wacn8vm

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
Suite: 1 failed, 1672 passed, 1 skipped in 342.33s (0:05:42)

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

Mutants, conjuncts and the Done line: pending (run at the build commit, which holds this 05; added in the next commit).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat` lists only scripts/probe_guardrails.py and tests/test_probe_guardrails.py; neither is in TRIGGER or TRIGGER_DIRS)

## Deviations from plan
- none so far.

## Recurring issues checked
Read logs/recurring-issues.md before the build. Open or ESCALATED entries: RI-001, RI-014, RI-016, RI-017, RI-018; also GUARDED RI-002, RI-006, RI-007, RI-009, RI-010, RI-012, RI-015 as 04 names.
RI-018: built (Files 1-2); status for A1 pending the mutant run.
