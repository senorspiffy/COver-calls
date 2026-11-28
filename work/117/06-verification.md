# 06 Verification - 117
Verdict: PASS (round 2; earlier rounds: FAIL round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-117-r1-479g1lhu
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-117-r2-ya_sf55a

Every run below was made in worktrees inside that dir, added with `git worktree add --detach`: `head` (ffdabc8: suite, checks, whole-output, `--added` live run), `mut` (ffdabc8: mutants; restored from the original text, `restored: True`, `git status --porcelain` empty) and `r113` (8529267: 113 replay). No `git stash`, no checkout switch, no file in the main checkout touched except this file and the log line.

Round 2: worktrees `head` (979ea88: suite, check_handoff, py3.11 compile) and `mut` (979ea88: X1-X3 mutants, restored from the original text, `restored: True`, `git status --porcelain` empty) inside the r2 dir, both added with `git worktree add --detach`. No `git stash`, no checkout switch; in the main checkout only this file, 07 and the log line were written.

## I1 audit (plan vs research)
- The plan follows 03's Implementation map step by step (Rule trace table: every 03 step and Missing-inputs row maps to a plan line or test; the only DROPPED row, ref freshness, has a reason and is covered by T-117's "after `git fetch origin`" plus the pasted fetch exit).
- T-117, D-117 and U-117 in the plan are 03's texts word for word (checked against the built files below).
- Additions beyond 03 are all named and reasoned (C1-C6): C1 census rows (needed by `test_git_call_census`), C2 path guard (sourced: git t4010 empty output for a non-matching pathspec, Extra research 1), C3 function names, C4 exit/text for `confirm not computed`, C5 exact usage/exit 2, C6 absent-case tests. No unsourced rule addition.
- Extra research 4 reasons that an added line beginning `diff --git ` "is never read as a section start" because it arrives as `+diff --git ...`, but the plan gives that case no test or mutant. That gap is what fails this round (I2 audit, finding F1); it is an I2 fix (a test), the plan itself needs no change.

## I2 audit (build vs plan)
Line-by-line against 04 Files 1-3 (`git diff 3eaea27 ffdabc8`):
- templates/build-plan.md: T-117 is line 7, once, right after T-RB (L6). Nothing else changed. Matches.
- scripts/check_pipeline.py: U-117 on the line after `--next-id` in the docstring; `_ADDED_FLAGS` is exactly the plan's tuple; `_added_lines`, `added_hits`, `added_k`, `added_report` follow Files 2 (a)-(h), including guard order (usage, env, branch read, fetch_coverage, shallow, path guard, refs), the L1721 ref filter (not `open_branches()`), the n = 0 line, the per-ref output format, k_max on every confirm failure, exit 0/1/2. `main` has the one dispatch line after `_UNREAD.clear()`, before `--next-id`. Matches.
- tests/test_pipeline_check.py: the 4 GIT_CENSUS rows are word for word; tests 1-20 present; 29 ids.
- Deviations 1-3 and 5 in 05 are justified (orchestrator build order; census total 51 -> 56 is the mechanical half of C1; 3 extra confirm rows the plan allowed; fail-safe limit of C2).
- Deviation 4 (split on `"\n"` only, not `splitlines()`) is correct code but has no test; see F1.
- Connectivity re-done: `main` -> `added_report` -> `added_k` -> `added_hits` -> `_added_lines`; `added_k` -> `_added_lines` for the merge-tree confirm; `_ADDED_FLAGS` read by `_added_lines` (and by test 17's fake), `ADDED_USAGE` by `added_report`. Live CLI run below reaches every layer. No TODO, no new untracked file, no ccbot/ change (`git diff --stat 3eaea27 ffdabc8 -- ccbot/` empty, so 05's 38 grep hits are all pre-existing, reason holds).
- Missing data: every absent input prints `not computed`, never k = 0 (my M11, M12 kills below; typo path live run gives `not computed`, exit 1).
- Data-window edges: not applicable (no time series read).
- 001 rule: not touched. No simulator/replay of the bot rule (item 062 not applicable).

### Findings (sent back to I2)
F1 (RI-012 / item 059 rule: text classification needs a negative test with the pattern inside other text). `_added_lines` classifies git diff output lines by text prefix (`diff --git `, `@@`, `+`). The only embedded-pattern negative test is `++fy` (the `+++` header). There is none for `diff --git ` inside an added line, and none for the `"\n"`-only split (05 Deviation 4). Three mutants survive the whole 117 test set, and each one turns a true k = 1 into k = 0, the unsafe side (the caller's code would be removed):

| Mutant | Change | Result (`-k "test_added_ or census"`) |
|---|---|---|
| X1-in | `if "diff --git " in line:` | 36 passed: survives |
| X2-lstrip | `if line.lstrip("+").startswith("diff --git "):` | 36 passed: survives |
| X3-splitlines | `for line in out.splitlines():` | 36 passed: survives |

Probe (scratch repo, `added_k("origin/fix", CALLS, paths)`): fix adds to calls.txt the lines `diff --git a/q b/q` then `(d, e, g) = f(y)` in one hunk, and to ff.txt the lines `x\x0cdiff --git a/q b/q` then `(d, e, g) = f(y)`:
```
real ['calls.txt'] k = 1 [('calls.txt', '(d, e, g) = f(y)')] None
real ['ff.txt'] k = 1 [('ff.txt', '(d, e, g) = f(y)')] None
X1-in ['calls.txt'] k = 0 [] None
X1-in ['ff.txt'] k = 0 [] None
X2-lstrip ['calls.txt'] k = 0 [] None
X2-lstrip ['ff.txt'] k = 1 [('ff.txt', '(d, e, g) = f(y)')] None
X3-splitlines ['calls.txt'] k = 1 [('calls.txt', '(d, e, g) = f(y)')] None
X3-splitlines ['ff.txt'] k = 0 [] None
```
The built code is right; the tests do not hold it. Fix for I2 (tests only, no code change expected): add a fixture test, e.g. `test_added_diff_header_inside_added_line_counts`, where the branch adds in one hunk a line holding `diff --git a/q b/q` (both at column 0 and inside other text, e.g. `x diff --git a/q b/q`) followed by NEW117, and a line `x\x0cdiff --git a/q b/q` followed by NEW117 in a second file; expect k = 2 and both NEW117 hits. Then show in 05 that X1-in, X2-lstrip and X3-splitlines are each killed (paste the env-check lines, RI-015), and add them to the mutant table.

No other finding.

### Round 2 (I2 commit 979ea88)
- `git show --stat 979ea88`: tests/test_pipeline_check.py (+15), work/117/05-build-report.md, one log line. No code change, as F1 asked. (The 3eaea27..979ea88 range also holds 114's commit 9849015: tests/test_agent_tools.py and templates/build-plan.md; those belong to 114, not 117.)
- New test `test_added_diff_header_inside_added_line_counts`: calls.txt adds, in one hunk, `diff --git a/q b/q` (column 0), `x diff --git a/q b/q` (inside other text), then NEW117; ff.txt adds `x\x0cdiff --git a/q b/q` then NEW117. Asserts why None, confirm None, k = 2 and both NEW117 hits in order. This is the embedded-pattern negative test that RI-012 / item 059 asks for; it matches F1's requested fixture.
- I re-ran X1-in, X2-lstrip and X3-splitlines myself (below): each is now killed by exactly that test. F1 is closed.
- Round 2 findings: none.

## Tests re-run (output)
Full suite in `head` (`env -u PYTEST_ADDOPTS PY_COLORS=0 PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-suite python3 -m pytest -q -p no:cacheprovider -rs`):
```
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
1131 passed, 1 skipped in 182.00s (0:03:01)
exit 0
```
Same count as 05 (1131 passed, 1 skipped). The one skip is the exchange_calendars import, not the py3.10/3.11 compile test. python3.10 is not on PATH; python3.11 is, so `test_every_py_compiles_on_oldest_python` ran under 3.11. By hand:
```
python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py -> python3.11 exit 0
```

Exact texts (head worktree, against 03's fenced blocks):
```
T-117 count 1, line 7 (line 6 is T-RB)
D-117 True (in normalised added_hits.__doc__)
U-117 True (module docstring)
```

check_handoff (`python3 scripts/check_handoff.py 117`, exit 0):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 68
totals line: 68 rows -> 45 as-is, 22 fixed, 1 removed
PASS
```

Mutants re-run by me in `mut` (PYTHONDONTWRITEBYTECODE=1, fresh PYTHONPYCACHEPREFIX each; each edit asserted to match once), a sample of 05's plus my three:
```
M1: env True .../i3-117-r1-479g1lhu/pyc-M1-k0q0z8bm | 9 failed, 27 passed, 562 deselected in 9.53s | failed: test_added_confirm_not_computed[conflict], [fail], [no-git], [no-tree], [tree-diff], test_added_criss_cross_merge_tree_decides[cc2], [cc], test_added_new_line_counts_1, test_added_old_text_counts_0
M3b: env True .../pyc-M3b-up_f22cj | 1 failed, 35 passed, 562 deselected in 4.77s | failed: test_added_plus_plus_line_counts_once
M5: env True .../pyc-M5-wa6dm35g | 7 failed, 29 passed, 562 deselected in 4.96s | failed: test_added_confirm_not_computed[x5], test_added_criss_cross_merge_tree_decides[cc2], [cc]
M11: env True .../pyc-M11-_t1j7832 | 1 failed, 35 passed, 562 deselected in 4.46s | failed: test_added_path_matching_nothing_not_computed
M12: env True .../pyc-M12-4htyi20p | 5 failed, 31 passed, 562 deselected in 5.16s | failed: test_added_confirm_not_computed[x5]
X1-in: env True .../pyc-X1-in-nxm51l2z | 36 passed, 562 deselected in 4.23s | failed: -
X2-lstrip: env True .../pyc-X2-lstrip-odyd3ms5 | 36 passed, 562 deselected in 4.42s | failed: -
X3-splitlines: env True .../pyc-X3-splitlines-qdfikl88 | 36 passed, 562 deselected in 8.51s | failed: -
X4-at-in: env True .../pyc-X4-at-in-jqg_1zhx | 36 passed, 562 deselected in 4.35s | failed: -
restored: True
```
(`...` = /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-117-r1-479g1lhu.) My kills match 05's. X4-at-in (`"@@" in line` for the first-hunk test) survives too, but it is near-equivalent: before the first `@@` a section holds only git header lines, so it changes nothing unless a path itself holds `@@`. Not a finding.

BUG guardrail (step 3): the fix (`--added`, merge-base diff) and the guardrail (T-117 in the I1 template, pinned by test 19; F-i fixture) are both in place. The guardrail catches the original error: M1 (diff from HEAD, the C1 method) fails `test_added_old_text_counts_0` and 8 more, and on the real 113 refs the new method gives 0 where the C1 method gives 1 (113 replay below).

RI-001 feasibility: every count is re-measured by the suite (F-i 0, F-ii 1, F-copy 1, F-del 0, F-pp 1, F-ren 1, F-un not computed, F-cc {0, 1} k 0, F-cc2 {1, 2} k 1, F-n0 0 branches, F-main 1, F-path not computed; all passed). T-117 cites no number.

RI-002 default probe: the removed-default analogue here is a failure read as 0. M12 (`"k": 0` on a failed confirm) fails 5 tests, M11 (path guard off, silent 0) fails 1; both restored.

Whole-output check (head worktree, cwd = its root, full clone: `git rev-parse --is-shallow-repository` false; base script = `git show 3eaea27:scripts/check_pipeline.py`):
```
base exit 0
head exit 0
140
140
diff exit 0
```

113 replay (worktree `r113`, detached at 8529267, head module imported):
```
8529267acb1d89f59a4b5c4e5dd4186e85337eb3
94a20a5900b161841573316df66b320d02391ae6
({'94a20a5900b161841573316df66b320d02391ae6': []}, None)
({'k': 0, 'bases': {'94a20a5900b161841573316df66b320d02391ae6': []}, 'hits': [], 'confirm': None}, None)
M1-style tip-to-tip: ([('scripts/check_pipeline.py', '    scope, opened, (waived, waived_line, who) = parse_request(req_text)')], None)
```
Live CLI in `head` after `git fetch origin` (fetch exit 0):
```
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
added exit 0
ADDED: not computed (path script matches no file in HEAD) (item 117)
typo exit 1
```
Same as 05.

## Tests re-run (round 2)
Mutants in `mut` (979ea88), `python3 <r2 scratch>/mutants.py`, each edit asserted to match once, fresh `PYTHONPYCACHEPREFIX` per mutant, env check first (RI-015):
```
X1-in: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-117-r2-ya_sf55a/pyc-X1-in-c35thphr | 1 failed, 36 passed, 562 deselected in 12.22s | failed: test_added_diff_header_inside_added_line_counts
X2-lstrip: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-117-r2-ya_sf55a/pyc-X2-lstrip-z0xlxkmg | 1 failed, 36 passed, 562 deselected in 4.32s | failed: test_added_diff_header_inside_added_line_counts
X3-splitlines: env True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-117-r2-ya_sf55a/pyc-X3-splitlines-qvnzy7av | 1 failed, 36 passed, 562 deselected in 4.81s | failed: test_added_diff_header_inside_added_line_counts
restored: True
```
`git -C <r2>/mut status --porcelain` printed nothing. Unmutated 117 set: `37 passed, 562 deselected in 4.67s`; `--collect-only -k "test_added_" | grep -c "::test_added_"` = 30 (05 says 30).

Full suite in `head` (979ea88), same command as round 1:
```
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1139 passed, 1 skipped in 184.25s (0:03:04)
exit 1
```
Same count as 05 round 2 (1 failed, 1139 passed, 1 skipped). The one failure is `test_repo_pipeline_has_no_skipped_items`, whose only bad lines at 979ea88 are `117: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 117` (my round-1 06 as committed; INCOMPLETE: none, SKIPPED: none). It clears with this PASS round. The skip is exchange_calendars, not the py3.10/3.11 compile test; python3.10 is not on PATH, python3.11 is, so `test_every_py_compiles_on_oldest_python` ran under 3.11. By hand: `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py` -> exit 0.

`python3 scripts/check_handoff.py 117` (in `head`):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 68
totals line: 68 rows -> 45 as-is, 22 fixed, 1 removed
PASS
exit 0
```
Connectivity: unchanged from round 1 (no code change in 979ea88); the new test calls `added_k`, which reaches `added_hits` and `_added_lines`.

## Real-data effect (diff_reports output, pasted)
not required (scripts/check_pipeline.py, templates/build-plan.md, tests/test_pipeline_check.py; no TRIGGER or TRIGGER_DIRS file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-002, RI-012, RI-015, RI-011, RI-010, RI-008, RI-009, RI-006
- RI-001 (ESCALATED): every fixture count re-measured by the suite; n = 0 defined (test 9); dated live replay re-run (0 hits); no number in rule text. Holds.
- RI-014 (OPEN): shallow and single-branch clones give not computed (tests 12, 11 pass); my live run is in a full clone. Holds.
- RI-002 (GUARDED, this item's class): every git failure gives a reason; M11/M12 killed. Holds.
- RI-012 (GUARDED): round 1 FAIL (F1); round 2 holds: `test_added_diff_header_inside_added_line_counts` puts `diff --git ` at column 0, inside other text and after a form feed; X1-X3 each killed by it.
- RI-015: every mutant line carries `True <fresh pyc dir>`.
- RI-011: merge-base --all and merge-tree without `--merge-base` (test 8 cc/cc2 pass, M5 killed).
- RI-010: T-117, D-117, U-117 pinned (tests 19, 20) and checked word for word against 03.
- RI-008: python3.11 py_compile exit 0; python3.10 not on PATH.
- RI-009: all work in my own detached worktrees; no stash, no checkout switch.
- RI-006: suite count 1131 passed, 1 skipped equals 05's line.
Round 2 checked again: RI-001, RI-014, RI-002, RI-012, RI-015, RI-009, RI-006, RI-008 (all hold as above; suite count equals 05 round 2).
Not touched: RI-003, RI-004, RI-005, RI-007, RI-013.

## Pipeline line (step 2)
check_pipeline line: `117: awaiting A1 (FULL)` (round 2; round 1 was `117: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`)

## Sent back / sent to Audit
Sent back to I2 (round 1): F1 only. Add the embedded `diff --git ` / form-feed fixture test, show X1-in, X2-lstrip and X3-splitlines killed in 05 under `## Test output (round 2, pasted)`, re-run the suite. No plan change (I1 not needed). No 07 written; not sent to Audit.

Round 2: PASS, F1 closed, no new finding. Sent to Audit: work/117/07-audit-task.md.
