# 05 Build report - 117
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r2-x0d0c_44

Round 2 (I3 round 1 FAIL, finding F1; plan unchanged): tests only. One worktree `mut` was made with `git worktree add --detach` at 7418402 inside the round-2 scratch dir, with this round's tests/test_pipeline_check.py copied in; mutants X1-X3 ran there only and the file was restored from its original text (`restored: True`). No `git stash`, no checkout switch, no other item's file touched.

Base: 3eaea27 (daily-fixes/2026-11-27, I1 commit of 117), stacked on PR #40 (RULES BRANCH). Build order was changed by the orchestrator to 117 first, so 114 and 115 are not built yet. B is therefore measured at 3eaea27 without them (see Deviations 1). Three worktrees were made with `git worktree add --detach` inside the scratch dir above: `base` (3eaea27, base suite and base script), `mut` (3eaea27 plus this build's 3 files copied in, mutants only) and `r113` (8529267, the 113 replay). After use each one was removed with `git worktree remove --force`. Each mutant was restored in `mut` from the file's original text, and `cmp` against the main checkout printed `same` for all 3 files. I ran no `git stash` and did not switch the main checkout. I did not touch work/114/ or work/115/ (an untracked work/115/03-handoff.md appeared during the build; it is not mine).

## Changes made (file: what changed)
- templates/build-plan.md: T-117 inserted as line 7, one physical line, word for word from 03, right after T-RB. Nothing else changed.
- scripts/check_pipeline.py:
  - Module docstring: U-117 inserted on the line after the `--next-id` Usage line.
  - New code between `open_branches` and `_open_at`: `_ADDED_FLAGS`, `ADDED_USAGE`, `_added_lines`, `added_hits` (docstring has D-117 word for word plus "Binary files are not read (item 117)."), `added_k` and `added_report`, as the plan's Files 2 describes.
  - `main`: one dispatch, `if argv[:1] == ["--added"]: return added_report(argv[1:])`, right after `_UNREAD.clear()` and before `--next-id`. `main` makes no new git call.
- tests/test_pipeline_check.py:
  - `GIT_CENSUS`: the 4 rows from the plan, word for word. The AST counts match (`test_git_call_census` passes).
  - `test_git_call_census`: the total `== 51` became `== 56` (`+ 5 (117)` added to the comment). See Deviations 2.
  - Round 2 (F1): new test `test_added_diff_header_inside_added_line_counts` after `test_added_plus_plus_line_counts_once`. The branch adds to calls.txt, in one hunk, `diff --git a/q b/q`, `x diff --git a/q b/q`, then NEW117; and to ff.txt `x\x0cdiff --git a/q b/q` then NEW117. It asserts `added_k` gives k = 2, confirm None, hits `[("calls.txt", NEW117), ("ff.txt", NEW117)]`. No code change.
  - New block at the end of the file, headed `# Item 117 (RI-002 class): lines a branch added since its merge base with HEAD.` It holds the constants `T117_TEMPLATE_LINE`, `D117`, `U117` and `CALLS`, plus `T117`, `NEW117`, `USAGE117` and `DIFF117`. Helpers: `_calls_repo`, `_commit117`, `_sha`, `_at117`, `_f_ii`. Tests 1-20 from the plan, 29 collected ids (Deviations 3).

File counts (round 2, this round's working tree vs 7418402; only the test file changed this round):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
1
```
Round 1 file counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
3
```

## Connectivity check
- [x] every new function/rule is used:
  - `main` calls `added_report`, which calls `added_k`, which calls `added_hits`, which calls `_added_lines`. `added_k` also calls `_added_lines` for the merge-tree confirm.
  - `_ADDED_FLAGS` is read by `_added_lines`, and `ADDED_USAGE` by `added_report`.
  - T-117 is read by I1 in build-plan.md and pinned by test 19. D-117 and U-117 are pinned by test 20.
  - Each of the 29 new ids ran in the suite.
- [x] every input has a source, every output has a consumer:
  - Inputs: argv (regex, paths), os.environ, and git (branch list, fetch refspec, shallow file, ls-tree, merge-base, diff, merge-tree).
  - Output: stdout lines and an exit code (0/1/2), read by the agent that runs the T-117 check. 116's I2 is the first consumer. The 113 replay output below is the first live record.
- [x] every branch ends in a defined result:
  - Usage error: stderr line, exit 2.
  - Env var set, branch read failure, fetch_coverage not full, shallow clone, path read failure, path matching nothing: one `ADDED: ... not computed (...) (item 117)` line each, exit 1.
  - n = 0: `ADDED: 0 open branches; diff not run (item 117)`, exit 0.
  - Per ref: either `k = ...` or `not computed (<reason>)`. Any not-computed ref gives exit 1.
  - merge-base: None, exit 1, other exit, no SHA. Each gives a reason (tests 7, 16).
  - Per-base diff failure gives a reason (16).
  - merge-tree: None, exit 1, other exit, no tree, or a failed tree diff. Each keeps k = k_max with `confirm not computed (<reason>)`, exit 0 per the plan's C4 (17, all 5 cases).
  - Clean merge-tree: `merge-tree clean` (8).
- [x] no leftover TODOs or unused files: `grep -n TODO scripts/check_pipeline.py` printed nothing. There are no new files outside work/.
- Missing-data policy:
  - `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/` gives 38 hits. All are pre-existing: `git diff --stat -- ccbot/` is empty and this item changes no ccbot/ file, so there is no new or changed hit.
  - No dataclass is added.
  - There is no `>`/`<` test on a value that could be NaN. The new comparisons are on git exit codes (int) and `len()`.
  - Not one absent input defaults to 0. Each absent input prints `not computed`, which means keep the old code.
- Feasibility numbers (real, from pytest). Each fixture's assert pins the count, and every listed test passed:
  - F-i 0
  - F-ii 1, CLI exit 0
  - F-copy 1
  - F-del 0
  - F-pp 1 (`++fy`)
  - F-ren 1
  - F-un not computed, exit 1
  - F-cc per base {fix: 0, daily: 1}, then k 0
  - F-cc2 {fix: 1, daily: 2}, then k 1
  - F-n0: 0 branches, exit 0
  - F-main k = 1
  - 113 replay: 1 base (94a20a5), 0 hits. The C1 tip-to-tip method gives 1 hit on the same refs.

## Test output (pasted, not summarized)
Each later round's runs go under their own level-2 heading `## Test output (round N, pasted)`, never under a `###` heading or a `Round N ...` heading (item 091).

Base suite B, at 3eaea27 in the scratch worktree `base` (`env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider`), last line:
```
1102 passed, 1 skipped in 105.36s (0:01:45)
```
Build, `python3 -m pytest -q` from the repo root, last two lines:
```
....................................................                     [100%]
1131 passed, 1 skipped in 104.92s (0:01:44)
```
Round 1 `Suite:` line (superseded by round 2 below): `1131 passed, 1 skipped in 104.92s (0:01:44)`

1131 = 1102 + 29, and skips are unchanged (1). New ids:
```
$ python3 -m pytest -q --collect-only tests/test_pipeline_check.py -k "test_added_" | grep -c "::test_added_"
29
```
Still green: `test_rules_branch_template_line[templates/build-plan.md]`, `test_git_call_census`, `test_read_census`, `test_from_site_census`, and every default-run test (the full suite passed).

py_compile (RI-008):
```
$ python3.11 -m py_compile scripts/check_pipeline.py; echo "py311 exit $?"
py311 exit 0
```

### Mutants
These ran in the scratch worktree `mut` with `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` per mutant. The env check printed by `python3 -c "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"` is at the start of each line. Command per mutant: `python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census"`. Every edit was asserted to match exactly once before it was applied.
```
M1: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M1 | 9 failed, 27 passed, 562 deselected in 7.27s | failed: test_added_confirm_not_computed[conflict], test_added_confirm_not_computed[fail], test_added_confirm_not_computed[no-git], test_added_confirm_not_computed[no-tree], test_added_confirm_not_computed[tree-diff], test_added_criss_cross_merge_tree_decides[cc2], test_added_criss_cross_merge_tree_decides[cc], test_added_new_line_counts_1, test_added_old_text_counts_0
M2: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M2 | 2 failed, 34 passed, 562 deselected in 3.93s | failed: test_added_delete_counts_0, test_added_rename_counts_with_no_renames
M3: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M3 | 1 failed, 35 passed, 562 deselected in 7.37s | failed: test_added_plus_plus_line_counts_once
M3b: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M3b | 1 failed, 35 passed, 562 deselected in 3.87s | failed: test_added_plus_plus_line_counts_once
M4: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M4 | 1 failed, 35 passed, 562 deselected in 4.38s | failed: test_added_rename_counts_with_no_renames
M5: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M5 | 7 failed, 29 passed, 562 deselected in 4.82s | failed: test_added_confirm_not_computed[conflict], test_added_confirm_not_computed[fail], test_added_confirm_not_computed[no-git], test_added_confirm_not_computed[no-tree], test_added_confirm_not_computed[tree-diff], test_added_criss_cross_merge_tree_decides[cc2], test_added_criss_cross_merge_tree_decides[cc]
M6: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M6 | 6 failed, 30 passed, 562 deselected in 4.60s | failed: test_added_confirm_not_computed[conflict], test_added_confirm_not_computed[fail], test_added_confirm_not_computed[no-tree], test_added_confirm_not_computed[tree-diff], test_added_criss_cross_merge_tree_decides[cc2], test_added_criss_cross_merge_tree_decides[cc]
M7: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M7 | 1 failed, 35 passed, 562 deselected in 4.42s | failed: test_added_unrelated_history_not_computed
M8: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M8 | 2 failed, 34 passed, 562 deselected in 4.83s | failed: test_added_diff_env_not_computed[GIT_DIFF_OPTS], test_added_diff_env_not_computed[GIT_EXTERNAL_DIFF]
M9: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M9 | 1 failed, 35 passed, 562 deselected in 5.12s | failed: test_added_shallow_not_computed
M10: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M10 | 1 failed, 35 passed, 562 deselected in 5.11s | failed: test_added_lists_main_when_head_behind
M11: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M11 | 1 failed, 35 passed, 562 deselected in 4.59s | failed: test_added_path_matching_nothing_not_computed
M12: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M12 | 5 failed, 31 passed, 562 deselected in 5.30s | failed: test_added_confirm_not_computed[conflict], test_added_confirm_not_computed[fail], test_added_confirm_not_computed[no-git], test_added_confirm_not_computed[no-tree], test_added_confirm_not_computed[tree-diff]
M-D: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M-D | 1 failed, 35 passed, 562 deselected in 5.18s | failed: test_added_docstrings
M-U: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M-U | 1 failed, 35 passed, 562 deselected in 4.43s | failed: test_added_docstrings
M-T: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r1-r8rmlhsd/pyc-M-T | 1 failed, 35 passed, 562 deselected in 4.55s | failed: test_added_rule_template_line
```
16 of 16 killed, each by its expected killer from the plan's table. How each mutant was written:
- M1: `_added_lines("HEAD", ref, ...)` in added_hits.
- M2: the `+` test was dropped.
- M3: the `@@` rule was replaced by "a `+` line not starting `+++`".
- M3b: every `+` line counts.
- M4: `"--no-renames"` was removed from `_ADDED_FLAGS`.
- M5: `split()[:1]`.
- M6: `merge = None if True else _git(...)`, so the AST census is unchanged and k = k_max.
- M7: `return {}, None`.
- M8, M9 and M11: each guard was made dead.
- M10: `refs = [b["ref"] for b in open_branches()]`.
- M12: `"k": 0` on a failed confirm.
- M-D and M-U: the text was deleted.
- M-T: the line was deleted.

Under M6, `test_added_confirm_not_computed[no-git]` still passes. That is expected: M6 itself forces the merge-tree no-git path, so that case's result does not change. M6 is killed by 6 other ids.

### Whole-output check (03 step 5)
The main checkout is a full clone (`git rev-parse --is-shallow-repository` printed `false`; the fetch refspec is `+refs/heads/*:refs/remotes/origin/*`). The base script is 3eaea27's `scripts/check_pipeline.py` from the `base` worktree. The head script is this build's. Both ran with cwd = /home/claude/cover-calls, on the same working tree:
```
base exit 0
head exit 0
 140 .../wo-base.txt
 140 .../wo-head.txt
$ diff wo-base.txt wo-head.txt; echo "diff exit $?"
diff exit 0
```
The output is identical (no line differs, not even one naming 117) and the exit code is the same.

### 113 replay (03 step 6)
This ran in the scratch worktree `r113`, detached at 8529267, with cwd at its root and the build's check_pipeline module imported:
```
$ git rev-parse HEAD
8529267acb1d89f59a4b5c4e5dd4186e85337eb3
$ git merge-base --all HEAD edfa114
94a20a5900b161841573316df66b320d02391ae6
$ git diff --stat 94a20a5 edfa114
 logs/audit/2026-11-26.md      | 109 ++++++++++++++++++++++++++++++++++++++++++
 logs/efficiency/2026-11-26.md |   3 ++
 2 files changed, 112 insertions(+)
cp.added_hits("edfa114", re.compile(r"\(\w+, \w+, \w+\) = (cp\.)?parse_request\("), ["scripts", "tests"]):
({'94a20a5900b161841573316df66b320d02391ae6': []}, None)
cp.added_k(...same...):
({'k': 0, 'bases': {'94a20a5900b161841573316df66b320d02391ae6': []}, 'hits': [], 'confirm': None}, None)
tip-to-tip (C1 method): ([('scripts/check_pipeline.py', '    scope, opened, (waived, waived_line, who) = parse_request(req_text)')], None)
```
Result: 1 base (94a20a5) and 0 hits, as expected. The C1 method gives 1 on the same refs.

On the branch head (main checkout):
```
$ git fetch origin; echo "fetch exit $?"
fetch exit 0
$ python3 scripts/check_pipeline.py --added '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(' -- scripts tests; echo "added exit $?"
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
added exit 0
```
116's I2 can reuse this output. origin/main is not listed because it is merged into HEAD.

### PR body (03 step 7), for the orchestrator
The section "Rule text for your review (item 117)" must carry:
- T-117: templates/build-plan.md L7, word for word.
- D-117: in the `added_hits` docstring.
- U-117: module docstring L8.
- The replay result above: 1 base, 0 hits, where C1 gave 1.
- The C2 path guard text: `ADDED: not computed (path <p> matches no file in HEAD) (item 117)`.

## Test output (round 2, pasted)
New test alone, then the 117 set (main checkout, `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census"`):
```
37 passed, 562 deselected in 3.81s
$ python3 -m pytest -q --collect-only tests/test_pipeline_check.py -k "test_added_" | grep -c "::test_added_"
30
```
Mutants (scratch worktree `mut`, `python3 <scratch>/mutants.py`; each edit asserted to match once; fresh `PYTHONPYCACHEPREFIX` per mutant; env check `python3 -c "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"` at the start of each line, RI-015):
```
X1-in: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r2-x0d0c_44/pyc-X1-in-x3y7dvm_ | 1 failed, 36 passed, 562 deselected in 8.20s | failed: test_added_diff_header_inside_added_line_counts
X2-lstrip: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r2-x0d0c_44/pyc-X2-lstrip-22b6r971 | 1 failed, 36 passed, 562 deselected in 4.54s | failed: test_added_diff_header_inside_added_line_counts
X3-splitlines: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-117-r2-x0d0c_44/pyc-X3-splitlines-tgd4um4b | 1 failed, 36 passed, 562 deselected in 4.66s | failed: test_added_diff_header_inside_added_line_counts
restored: True
```
Mutant edits: X1-in `if "diff --git " in line:`; X2-lstrip `if line.lstrip("+").startswith("diff --git "):`; X3-splitlines `for line in out.splitlines():`. 3 of 3 killed (round 1's 16 plus these: 19 of 19). X4-at-in (I3's near-equivalent `"@@" in line`) is not a finding and was not added.

Full suite, `python3 -m pytest -q` from the repo root, last lines:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1139 passed, 1 skipped in 107.35s (0:01:47)
```
Suite: 1 failed, 1139 passed, 1 skipped in 107.35s (0:01:47)

The one failure is expected (item 071), not a defect of this build: `python3 scripts/check_pipeline.py` exits 1 and its only failing lines are
```
117: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
I3 FAIL: 117
A1 FAIL: none
SKIPPED: none
exit 1
```
Totals: 1139 passed + 1 failed = 1140 = 114's build total at 9849015 (its log line: 1 failed, 1138 passed = 1139) + 1 (this round's new test).

Missing-data grep (round 2): `grep -rnE ... ccbot/ | wc -l` printed 38, `git diff --stat HEAD -- ccbot/` is empty: all 38 hits pre-existing, none new or changed. The new test adds no dataclass field and no `>`/`<` test.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: scripts/check_pipeline.py, templates/build-plan.md, tests/test_pipeline_check.py; no TRIGGER file)

## Recurring issues checked (item 013)
I read logs/recurring-issues.md first and checked this output against each entry below.
- Open and ESCALATED entries:
  - RI-001 (ESCALATED): every count has a pinned fixture with its measured number (Feasibility above), there is a dated live replay (0 hits, 2026-11-27), and n = 0 is defined (test 9).
  - RI-014 (OPEN): shallow and single-branch clones give not computed (tests 12, 11).
- GUARDED entries this build touches:
  - RI-002: the C2 path guard. Every git failure has a reason.
  - RI-011: merge-base --all, merge-tree without `--merge-base` (test 8).
  - RI-010: T-117, D-117 and U-117 each pinned and mutated.
  - RI-012: exact template-line pin and no regex on prose.
  - RI-015: mutant env check pasted.
  - RI-008: py_compile 3.11.
  - RI-009: no checkout switch, no stash, mutants and replay only in scratch worktrees.
  - RI-006: 29 ids counted by command.

Round 2 checked again: RI-001, RI-002, RI-012 (F1: embedded `diff --git ` and form-feed negative test added, X1-X3 killed), RI-015 (env-check lines pasted), RI-009 (mutants only in the r2 scratch worktree), RI-006 (30 ids by command), RI-014.

RI-012: GUARDED, unchanged (117 round 2 adds the embedded-pattern negative test; X1-X3 killed)
RI-001: ESCALATED, unchanged (117 adds pinned counts and a dated replay; no new occurrence)
RI-002: GUARDED, unchanged (117 adds the --added helper; every unreadable input prints not computed; M11/M12 killed)
RI-014: OPEN, unchanged (117's --added refuses shallow and single-branch clones; tests 11, 12)

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

1. Build order: the plan assumed that 114 and 115 were built first. The orchestrator changed the order to 117 first, so B = 1102 is measured at 3eaea27 without 114/115. The plan's file split still holds: 114/115 touch tests/test_agent_tools.py and a Guardrail-tests line in templates/build-plan.md, while 117 adds line 7 after T-RB. Whoever builds 115 should expect T-117 at L7.
2. `test_git_call_census` also asserts the total `sum(seen.values()) == 51`. The plan's 4 rows add 5 calls, so I changed that line to `== 56` (`+ 5 (117)` in its comment). Without the change the suite goes red. It is the mechanical other half of C1 and changes no rule.
3. 29 new ids, not 26. The plan let I2 add the tree-diff failure row to test 17 ("I2 may add a row"). I also added `no-git` (merge-tree None) and `no-tree` (exit 0, empty output), the two other `added_k` confirm branches the plan defines. They are now tested, not silent. So test 17 has 5 ids instead of 2: 26 + 3 = 29.
4. `_added_lines` splits git's output on `"\n"` only, not `str.splitlines()`. The reason: splitlines also splits on `\x0c`, `\x1c`, ` ` and similar, so file content could forge a line starting `diff --git ` or `+`. The plan names no split method, so this is not a rule change.
5. Known limit, which follows from the plan's C2 guard: a path given to `--added` must match a file in HEAD. A path that only the branch adds (a new directory) prints `not computed` (keep the old code), never 0. That is the fail-safe side.
