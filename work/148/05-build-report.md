# 05 Build report - 148
Scratch dir: /home/claude/scratchpad/i2-148-r1-me3g45f8
Scratch dir: /home/claude/scratchpad/i2-148-r2-88tcwi77
Scratch dir: /home/claude/scratchpad/i2-148-r2-_l9y6s2g
Scratch dir: /home/claude/scratchpad/i2-148-r2-4knl_zkv

Round 1 (I2, 2026-12-07/08 UTC). Built from work/148/04-build-plan.md (FIT WITH CHANGES). Base: a58ffab (branch daily-fixes/2026-12-07). `git fetch origin` exit 0; `git rev-parse --is-shallow-repository` printed `false`. Open branches before the build: origin/claude/wheel-realtest-147 (work/147/* and logs/research only) and origin/claude/project-thread-f64g3k (journal/ only); neither changes a file this item changes (`git diff --stat $(git merge-base HEAD <ref>) <ref>`), `RULES BRANCH: none`.

## Changes made (file: what changed)
- `scripts/check_pipeline.py`:
  - Module docstring: new `ADOPTS` paragraph under UNTRACKED CHANGE with 03's c1-c6 rule text, the `ADOPT_LINE` pattern text verbatim (`Adopts: ([0-9a-f]{40})[ \\t]*` in the source, so `__doc__` holds `[ \t]*`), the BAD_LINE entry form, the order rule and the limits (40-hex only; squash/rebase gap c; a unit whose diff-tree failed is not read for c4; adoption is not approval).
  - Constants next to `UNTRACKED_FROM`: `ADOPT_LINE = re.compile(r"Adopts: ([0-9a-f]{40})[ \t]*")` and `ADOPT_PATH = re.compile(r"HEAD:work/(\d{3})/request\.md")`, both used with `.fullmatch` only.
  - New `_not_checked(why)`: a reason that already reads `not checked (...)` is kept, any other is wrapped as `not checked (<why>)` (see Deviations 2).
  - New `_adopt_rows(text)`: `[(n, sha or None)]` for each column-0 `Adopts:` line in `_md_lines` state `out` (c1); `ADOPT_LINE.fullmatch` gives the SHA, None = BAD_LINE.
  - New `_adopt_set(rev, path)`: the valid Adopts SHAs of `path` at `rev`; a failed `git show` is the empty set (c4, 04 step 5).
  - New `adopts(units)` (04 steps 1-6): one `git grep -l -e '^Adopts:' HEAD -- 'work/*/request.md'` (exit 1 = no candidates, exit 2+ or None = `not checked (git grep failed (exit <n>))`, failed True); each path taken only on `ADOPT_PATH.fullmatch`; one `git show HEAD:work/<ID>/request.md` per candidate (failure = `not checked (git show HEAD:<path> failed (exit <n>))`, failed True); BAD_LINE, NOT_A_UNIT (c2), NOT_UNTRACKED (c3, same test as the entry rule), ADDED_AFTER_CLOSE (c4, last adding unit from the walk's file lists, `_open_at(c^1, ID)`), CLEARED/ADOPTED (c5, last `A1 result:` at HEAD is PASS, case-insensitive). Returns `({sha: [(ID, state)]}, [entries], failed)`.
  - `untracked_changes`: returns a third element `(ADOPTS text, ADOPTS failed)`. Walk error -> `not checked (<error text>)`, failed False; shallow `below` -> `not checked (<_below_text>)`, failed False, entries never adopted; otherwise calls `adopts(units)`, drops entries with a CLEARED adopter, appends ` ADOPTED (<IDs>)` to entries with only ADOPTED adopters, keeps the 053 suffix and the cutoff note; all cleared -> `"none" + note, False`. `untracked[0]` and `untracked[1]` in `main()` are unchanged.
  - `main()`: prints `ADOPTS: <text>` right after `UNTRACKED CHANGE:` (`not checked (no git)` when `untracked` is None) and ORs `untracked[2][1]` into the exit code.
- `tests/test_pipeline_check.py`:
  - Helpers `_adopt_repo`, `_adopt_line`, `_drop_line`, `_adopts` (04's `_adopts(repo, cutoff)` -> `(code, untracked_line, adopts_line)`, on `_run`), `_note148`, `_entry148`, `_pass07`.
  - Fixtures T0-T16 plus T3b, T6b, T7b, T13b as 20 tests named `test_adopt_t*` (T2 and T3 share one test, as 04 states T3 as "PASS then FAIL"); `test_adopt_rule_in_docstring`; `test_claude_md_names_code_paths`.
  - Step 6: `assert "UNTRACKED CHANGE: none" in out.splitlines(), out` in `test_repo_pipeline_has_no_skipped_items`, right after `code, out = _run_head(...)`, before the stash/exit-code branch.
  - Forced by the plan's third tuple element and the file's census rule (Deviations 1): three existing call sites read `[:2]` / unpack three values; `GIT_CENSUS` gains `("adopts", "_git"): 3` and `("_adopt_set", "_git"): 1` with reasons, total 56 -> 60.
- `CLAUDE.md` (new, repo root, 19 lines, no HTML comment, no fence): the 04 Files 3 text; column-0 line ``Code paths: `ccbot/`, `config/`, `scripts/`, `tests/`, `.claude/`, `templates/` `` and, on its own line, "Also any `.py` file under a work item's folder (work/NNN/)."
- `work/148/request.md`: column-0 line `Adopts: f98d552fbceadb60d6fad169ced2dceee01f8e06` after `Date:`, outside any fence, in the same commit as this 05 and the code (148 has no 07 at that commit's parent, S-A2).

Changed-file count (items 123/128/118), at the build, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/check_pipeline.py
 M tests/test_pipeline_check.py
?? CLAUDE.md
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
All three listed paths are this round's. work/148/request.md is under work/ and not counted (04: "4 files"; 3 outside work/ plus request.md). Log field: `3 files changed`.

## Connectivity check
- [x] every new function/rule is used: `ADOPT_LINE` is used by `_adopt_rows` and pinned by `test_adopt_rule_in_docstring`; `ADOPT_PATH` by `adopts`; `_adopt_rows` by `adopts` and `_adopt_set`; `_adopt_set` by `adopts` (c4); `_not_checked` by `untracked_changes` (walk error and `below`); `adopts` by `untracked_changes`; the third tuple element by `main()` (print and exit code). Every new test helper is used by at least one `test_adopt_t*` test. CLAUDE.md is read by `test_claude_md_names_code_paths`.
- [x] every input has a source, every output has a consumer: inputs are HEAD's work/*/request.md (git grep/show), the `_walk` units, work/<ID>/request.md at `c` and `c^1`, and 07 at HEAD. Outputs are the `ADOPTS:` line and the ` ADOPTED (<IDs>)` suffix (read by A1's daily run and the person), the dropped entries (UNTRACKED CHANGE), and the exit code (A1, `test_repo_pipeline_has_no_skipped_items`).
- [x] every branch ends in a defined result: no candidate (grep exit 1) -> `ADOPTS: none` (T0); grep exit 2+ -> not checked, exit 1, nothing dropped (T16); show of a candidate at HEAD fails -> not checked, exit 1 (T16 leg 2); BAD_LINE (T4, T12), NOT_A_UNIT (T5, T6, T6b), NOT_UNTRACKED (T7, T7b, T8), ADDED_AFTER_CLOSE (T9, T10; also when no adding unit is found), ADOPTED (T1, T3, T3b), CLEARED (T2, T14, T15); walk error -> not checked (T13 leg 1, plus the existing walk-error tests, which now read `[:2]`); `below` -> not checked, never adopted (T13 leg 2); no git -> `not checked (no git)` (T13b). A path from grep that is not `HEAD:work/<3 digits>/request.md` is skipped (not an item).
- [x] no leftover TODOs or unused files: `git diff -U0 HEAD -- scripts/check_pipeline.py tests/test_pipeline_check.py | grep -nE "^\+.*(: (float|int) = [0-9]|TODO|FIXME| > | < )"` printed one line, `608:+    assert len(text.splitlines()) < 200` (the C-test's line count: two ints, no NaN possible). No new dataclass field; no other `>`/`<` test. No scratch file in the repo.
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/ config/` printed nothing, so 0 new or changed hits under ccbot/. The same pattern on the added lines of the two changed files (`git diff -U0 HEAD -- scripts/check_pipeline.py tests/test_pipeline_check.py | grep -nE "^\+.*(<pattern>)"`) printed two lines:
  - `114:+  ... for c, files in units if files is not None and path in files]` (c4): a unit whose diff-tree failed has no file list, so it is not read as an adding unit. It is never a pass: with no other adding unit the result is ADDED_AFTER_CLOSE (fails closed), and the failed unit is itself an UNTRACKED CHANGE entry (exit 1). Named as a limit in the docstring.
  - `127:+  verdicts = _a1_results(audit[0]) if audit is not None and audit[1] == 0 else []` (c5): a failed or absent 07 gives no verdicts, so `cleared` is False (ADOPTED, exit 1), never PASS (RI-002).
- Missing inputs (04 Guardrail tests): nothing is defaulted. No Adopts line -> T0; malformed -> T4, T12; 07 absent / no A1 line / last FAIL -> T1, T3b, T3; request.md absent at `c^1` -> T1, T14; no git -> T13b; shallow -> T13 (both legs); diff-tree failed -> T7b; git grep or show failed -> T16 (both legs); CLAUDE.md absent / no or duplicate `Code paths:` line -> C5 / C4 on `test_claude_md_names_code_paths`.

## Test output (pasted, not summarized)
Environment (RI-015, item 107), the pyc dir made by the item's mkdtemp command (prefix `pyc-`) inside the scratch dir; every python3 command below carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc
```

Check 1 (RI-008), python3.11 compile:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py; echo "exit $?"
exit 0
```

Check 2 (new tests):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "adopt or claude_md"
......................                                                   [100%]
22 passed, 818 deselected in 7.39s
```

Check 3 (full suite), run from the repo root on the build files (23:58:49 to 00:03:18 UTC), command `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -m pytest -q`, exit 1; tail of the output (the FAILURES block is the check_pipeline listing):
```
>       assert "UNTRACKED CHANGE: none" in out.splitlines(), out   # item 148: before the exit-code branch (RI-018)
...
E         I3 FAIL: 122
...
E         LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
...
E         UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E         ADOPTS: none
...
tests/test_pipeline_check.py:242: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1697 passed, 1 skipped in 268.07s (0:04:28)
```
Round 1's `Suite:` line (moved into this fence in round 2, item 082):
```
Suite: 1 failed, 1697 passed, 1 skipped in 268.07s (0:04:28)
```

Parent count: a scratch worktree of a58ffab (`git worktree add --detach` inside the scratch dir, removed afterwards) collected `1677 tests collected in 2.62s`; 1677 + 22 new = 1699 = 1 + 1697 + 1. The one failure is `test_repo_pipeline_has_no_skipped_items`, the known baseline failure (person-parked item 122: `I3 FAIL: 122`, `LOOP LIMIT: 122`; item 071, expected, not a defect of this build). Its first failing assert is now 148's step-6 line, as 04's step 6 risk note says: this run was made before the build commit, so the HEAD worktree had no committed Adopts line yet and printed `ADOPTS: none`; from the build commit on it prints the `ADOPTED (148)` entry (check 4), and only after 148's A1 PASS is committed does the assert hold, leaving 122 as the only cause.

Check 4 (branch HEAD after the build commit, 04 Tests and checks) and the mutants: further down in this section (they need the build commit, items 053/124).

Feasibility (RI-001; 04 Guardrail tests): Adopts selector, 1 eligible SHA (f98d552) of 1 UNTRACKED CHANGE entry: measured in check 4 below. S-F4 (03's hand count of 9 Tuesdays, which 03 says "I2 can confirm with the formula above"), computed with the bot's own code (read-only; `ccbot/expiries.py` `scan_calendar`, `fridays`, `pick_expiry(d, fridays(scan_calendar(d)), (5, 9))` for every Monday and Tuesday 2026-01-01 to 2028-12-31 that is a trading day in the table range); script `/home/claude/scratchpad/i2-148-r1-me3g45f8/sf4.py`:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 /home/claude/scratchpad/i2-148-r1-me3g45f8/sf4.py
Tuesdays with a 5-9 DTE weekly: 9
  2026-03-24 2026-04-02 9
  2026-06-09 2026-06-18 9
  2026-06-23 2026-07-02 9
  2026-12-15 2026-12-24 9
  2026-12-22 2026-12-31 9
  2027-03-16 2027-03-25 9
  2027-06-08 2027-06-17 9
  2027-12-14 2027-12-23 9
  2028-04-04 2028-04-13 9
Mondays with a 5-9 DTE weekly: 0
Mon/Tue dates outside the table (scan_calendar raises): 44
```
9 Tuesdays and 0 Mondays, as 03 S-F4 (same nine dates; each pick is the Thursday before a Friday holiday, 9 DTE). The 44 skipped Mon/Tue dates are the table edges (scan_calendar needs today - 35 d to today + 120 d inside `covers`), so the count holds for the table range only, as 03 says.

Check 4 (branch HEAD = build commit 649a9ed, full clone), lines other than `complete`/`LEGACY` kept (whole output `/home/claude/scratchpad/i2-148-r1-me3g45f8/check4.out`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/check_pipeline.py   (exit 1)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
140: STUCK (FULL, opened 2026-11-30, 8 day(s) with request.md only)
141: STUCK (FULL, opened 2026-11-30, 8 day(s) with request.md only)
142: STUCK (FULL, opened 2026-11-30, 8 day(s) with request.md only)
143: STUCK (FULL, opened 2026-11-30, 8 day(s) with request.md only)
144: STUCK (FULL, opened 2026-11-30, 8 day(s) with request.md only)
145: STUCK (FULL, opened 2026-11-30, 8 day(s) with request.md only)
148: in progress (FULL: next 06)
STUCK: 140, 141, 142, 143, 144, 145
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-05 (3 days)
  origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 148 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
ADOPTS: 148 f98d552 ADOPTED
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
$ git show 649a9ed^1:work/148/07-audit-task.md; echo "show exit $?"
fatal: path 'work/148/07-audit-task.md' does not exist in '649a9ed^1'
show exit 128
```
This is 04's expected branch-HEAD text: `UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: ...)`, `ADOPTS: 148 f98d552 ADOPTED`, exit 1 (also from `I3 FAIL: 122` / `LOOP LIMIT: 122`, person-parked, item 071). Feasibility measured: 1 eligible SHA (f98d552) of 1 UNTRACKED CHANGE entry, adopted. 148 has no 07 at the build commit's parent (S-A2). `INCOMPLETE: 148` here is this step not yet logged and the mutant markers not yet written; both are added below and in the log commit. No Deviation for R3 (item 119): the measured lines match 03/04.

Compound checks (04 Guardrail tests), at the build commit (`git show 649a9ed:scripts/check_pipeline.py | cmp - scripts/check_pipeline.py` printed nothing, exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/conjuncts.py scripts/check_pipeline.py adopts; echo "exit $?"
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes; echo "exit $?"
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
exit 0
```
Every printed key has one row in the first table below (first cell = the key); none is covered by an `equivalent:` line. The `--check` output is after the tables.

NOT LISTED kinds with n > 0 (items 114, 125):
- `adopts` other-call 25: hand rows ao1 (`dict(units)`), ao2 (`_adopt_set(f"{c}^1", path)`), ao3 (`_open_at(f"{added}^1", item)`), ao4 (c3 `_open_at(f"{sha}^1", ...)`). The other 21 calls: the five `_git` calls are pinned by `test_git_call_census` and by a01-a14/a44-a51 and M6/M10 (their results); `sorted`, `set`, `map`, `splitlines`, `dict`/`seen.add`, `rows.append` (x3), `by_sha.setdefault(...).append`, `_adopt_rows`, `_is_code`, `any`, `_a1_results`, `bool`, `.upper`, `_adopt_set(c, path)`: none: each feeds a value whose keys are rows above (a06, a15-a25, a33-a37, a52-a56, as1-as3) and every T fixture asserts the whole ADOPTS line, so a changed call shows in that text.
- `adopts` subscript 15: as1 (ADOPT_PATH `m[1]`), as2 (`verdicts[-1]`), as3 (`sha[:7]` in REFUSED); the rest (`grep[1]` x3, `grep[0]`, `show[1]`, `show[0]`, `walked[sha]`, `m[1]` in c3, `audit[0]`, `audit[1]`, `sha[:7]` in the state row, `m[1]` ADOPT_PATH group): none: each sits inside a keyed comparison or a whole-line assert (a01-a14, a25, a45-a51, T1/T2 exact text).
- `adopts` int-constant 19: ai1 (`(0, 1)` -> `(0, 2)`); the rest are the subscript indices above and `:7`; none: same reason.
- `untracked_changes` other-call 26: uo1 (`adopts(units)`), uo2 (`_not_checked(error[0])`, second run); the rest are on lines item 053/079 wrote (`_git`, `_note`, `_parts`, `_walk`, `_is_code`, `sorted`, `map`, `any`, `_open_at`, `entries.append` x2, `join` x3, `_below_text` x2, `len` x2) or are `isinstance` (u13), `by_sha.get` (M12/u17), `kept.append` (M7/ub1), `_not_checked(_below_text(...))` (T13 leg 2 asserts the whole tuple): none: unchanged logic or covered by the named rows.
- `untracked_changes` subscript 7: us1 (`error[1]`, second run); `error[0]` x2, `got[0]`, `c[:7]` x2, `m[1]`: none: whole-text asserts in T13, T16 and the 079 tests.
- `untracked_changes` binop 5: ub1 (`text + (ADOPTED suffix)`); `"none" + note` x2, the 053 suffix concatenation, `+ note`: none: whole-line asserts (T2, T5, T0).
- `untracked_changes` int-constant 7: the `[:7]`/`[0]`/`[1]` indices above; none: same.

Bytecode guard for the mutant runs (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc
```

Mutants, run 1. At the build commit 649a9ed (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (`git diff --stat 649a9ed -- scripts/mutants.py scripts/conjuncts.py` printed nothing). Rows file `/home/claude/scratchpad/i2-148-r1-me3g45f8/gen/rows.json`, cell file `/home/claude/scratchpad/i2-148-r1-me3g45f8/gen/meta.json`, written by `/home/claude/scratchpad/i2-148-r1-me3g45f8/gen/gen_rows.py`, which exits 1 unless each anchor occurs exactly once in its file (it printed `rows 107`, exit 0). Rows: one per conjunct key (56 + 21 = 77), the plan ids M1-M13 and C1-C5 (18), and 12 NOT LISTED hand rows. Selection: tests/test_pipeline_check.py with `-k "adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053"` (116 ids: every adopt/CLAUDE.md test and the 053/079/census tests that run `untracked_changes`; the whole file's BASE takes ~145 s per row, item 146 check 4) and 04's `--deselect`. Command (00:09:11 to 00:54:53 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/mutants.py --ref 649a9ed --rows /home/claude/scratchpad/i2-148-r1-me3g45f8/gen/rows.json --paths tests/test_pipeline_check.py -k "adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053" --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items --scratch /home/claude/scratchpad/i2-148-r1-me3g45f8/mut --timeout 300`, exit 0 (the `exit 0` line below was appended by the shell). Table cells are copied from the runner output by `/home/claude/scratchpad/i2-148-r1-me3g45f8/gen/mktable.py`. Whole runner output:
```
REF 649a9ed = 649a9ed6268744e96a0ecaadb444f38ccc62364e
FILE CLAUDE.md sha256 45019dcbf448e86c7c39a82d3d02e832646b5c085abcefdf8e16c0340392300a == 649a9ed62687:CLAUDE.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 649a9ed62687:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == 649a9ed62687:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 649a9ed62687:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 3cf6b463a674ed20a86571c671068de0667b48b0b3ab2197dc3fde7de08210d2 == 649a9ed62687:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-base-dkfrei4o
BASE exit 0 | 116 ids | 649a9ed62687 | 116 passed, 0 skipped
a01 KILLED | 21 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-0-6sy276bs
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a02 KILLED | 21 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-1-k300oaki
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a03 KILLED | 17 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-2-it7ng5os
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a04 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-3-602b4fvj
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a05 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-4-rpt7hzrs
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a06 KILLED | 17 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-5-wptd6bij
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a07 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-6-rmnytaw2
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a08 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-7-i98ye4nv
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a09 KILLED | 17 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-8-2w_3lk2a
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a10 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-9-4jtg4quj
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a11 KILLED | 17 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-10-wxy7vm6r
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a12 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-11-ugcmn6yl
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a13 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-12-m4qle65v
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a14 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-13-hi9xnjel
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a15 KILLED | 17 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-14-yoe2wfg8
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a16 KILLED | 15 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-15-q0k5h37l
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a17 KILLED | 15 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-16-a_deu72e
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a18 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-17-iw24ogj5
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a19 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-18-pyzget9o
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a20 KILLED | 10 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-19-3p5u54gw
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a21 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-20-068zk3lw
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a22 KILLED | 10 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-21-q0i90mdv
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a23 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-22-aminc3nr
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a24 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-23-j8tzvh2y
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a25 KILLED | 10 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-24-3kj17ari
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a26 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-25-kk9b7dbu
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a27 KILLED | 9 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-26-waajrhuy
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a28 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-27-fs5ssjaa
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a29 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-28-afz6bbnb
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a30 KILLED | 7 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-29-sueo4e5j
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a31 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-30-iahd6n4q
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a32 KILLED | 7 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-31-hmjt6rrc
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a33 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-32-_0_didhv
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a34 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-33-ho0rmkoe
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a35 KILLED | 8 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-34-algkpvlh
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a36 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-35-q_m57x_h
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a37 KILLED | 7 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-36-iwsq450c
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a38 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-37-5s_28dws
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a39 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-38-g1qg1_tr
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a40 KILLED | 7 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-39-a1n76c4c
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a41 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-40-olmpnnpk
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a42 KILLED | 9 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-41-ovq3tm_a
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a43 KILLED | 15 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-42-pscu4_yw
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a44 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-43-wnqcuz6c
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a45 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-44-t3enr6x9
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a46 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-45-jrjfjyfz
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a47 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-46-wqm2h6bq
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a48 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-47-s31zy4ri
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a49 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-48-n1fkhpwx
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a50 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-49-jjk_mlm6
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a51 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-50-5qgn176v
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a52 KILLED | 4 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-51-7jnuosl3
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a53 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-52-349lq3z2
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a54 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-53-vcuu_mu9
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a55 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-54-6ggeu2c9
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a56 KILLED | 7 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-55-lbfrsxk5
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u01 KILLED | 40 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-56-39il_r27
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t13b_no_git
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_shallow_clone_not_checked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_malformed_shallow_line_real_git_not_checked
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_non_utf8_shallow_line_no_traceback
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_read_or_unnamed_heading_is_not_stray[N3-below-cutoff]
    FAILED tests.test_pipeline_check::test_round_build_heading_is_incomplete[098-below-cutoff]
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_in_linked_worktree
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_shallow_boundary_on_second_parent_not_checked
    FAILED tests.test_pipeline_check::test_suite_below_cutoff_not_checked
    FAILED tests.test_pipeline_check::test_uncommitted_step_in_shallow_clone
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u02 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-57-mt1pwm0a
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u03 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-58-ztvsmkux
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u04 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-59-jf86dwl4
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u05 KILLED | 48 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-60-ywkcf44o
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_shallow_clone_not_checked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_inbox_shallow_clone_not_checked
    FAILED tests.test_pipeline_check::test_malformed_shallow_line_real_git_not_checked
    FAILED tests.test_pipeline_check::test_malformed_shallow_real_git_nothing_none
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_non_utf8_shallow_line_no_traceback
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_in_linked_worktree
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_shallow_boundary_on_second_parent_not_checked
    FAILED tests.test_pipeline_check::test_shallow_docs_only_orphan_exit_0
    FAILED tests.test_pipeline_check::test_shallow_exact_tests_entry_stays_incomplete
    FAILED tests.test_pipeline_check::test_shallow_fold_held_unknown_keeps_own_error
    FAILED tests.test_pipeline_check::test_shallow_gated_entries_not_checked
    FAILED tests.test_pipeline_check::test_shallow_merged_refs_fold_to_one_line
    FAILED tests.test_pipeline_check::test_shallow_other_agent_format_entry_stays
    FAILED tests.test_pipeline_check::test_shallow_three_readers_not_checked
    FAILED tests.test_pipeline_check::test_shallow_uncommitted_step_stays_incomplete
    FAILED tests.test_pipeline_check::test_stash_entry_with_bad_shallow_is_never_none
    FAILED tests.test_pipeline_check::test_tests_gate_not_entered_below_cutoff
    FAILED tests.test_pipeline_check::test_uncommitted_step_in_shallow_clone
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u06 KILLED | 27 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-61-m2k_bl1t
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u07 KILLED | 21 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-62-79el1izv
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u08 KILLED | 22 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-63-3f2htbhg
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u09 KILLED | 24 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-64-cghvkr_h
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_gated_entries_not_checked
    FAILED tests.test_pipeline_check::test_shallow_uncommitted_step_stays_incomplete
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u10 KILLED | 18 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-65-64ojyp6v
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u11 KILLED | 35 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-66-25pdjstw
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_shallow_gated_entries_not_checked
    FAILED tests.test_pipeline_check::test_shallow_merged_refs_fold_to_one_line
    FAILED tests.test_pipeline_check::test_shallow_three_readers_not_checked
    FAILED tests.test_pipeline_check::test_shallow_uncommitted_step_stays_incomplete
    FAILED tests.test_pipeline_check::test_tests_gate_not_entered_below_cutoff
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u12 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-67-fd7t5a2b
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u13 KILLED | 19 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-68-f4jzroa2
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u14 KILLED | 18 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-69-u92ggwoc
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u15 KILLED | 16 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-70-acwo9uze
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u16 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-71-s5e8ivcl
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u17 KILLED | 21 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-72-aniukoaw
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u18 KILLED | 6 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-73-310ekn6j
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u19 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-74-28bjap8c
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u20 KILLED | 16 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-75-8ck6v09t
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u21 KILLED | 28 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-76-vz3zld3w
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M1 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-77-k80vyo7e
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M2 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-78-_snsfp__
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M3 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-79-8vz3ftrf
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M4 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-80-y5pomq3e
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M5 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-81-n7cp11z_
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M6 KILLED | 4 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-82-_awxz58q
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_git_call_census
    FAILED tests.test_pipeline_check::test_read_census
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M7 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-83-j_nfxxn4
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M8 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-84-v12j6cgd
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M9 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-85-857nrmj2
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M10 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-86-hgjsvybl
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M11 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-87-0s5cps2s
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M12 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-88-kdh95y58
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M13 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-89-yvbx7tbz
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
C1 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-90-ygkxlzgv
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
C2 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-91-9nmu1pyz
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
C3 KILLED | 2 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-92-_z0962he
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
    FAILED tests.test_pipeline_check::test_untracked_from_is_fixed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
C4 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-93-quvxjrfw
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
C5 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-94-h4t_cvu4
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
ao1 KILLED | 12 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-95-5mwql3jy
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao2 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-96-3ut5of62
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao3 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-97-pgxznylg
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao4 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-98-zw04r2dc
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
as1 KILLED | 17 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-99-2abymstt
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
as2 KILLED | 1 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-100-3f71skg0
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
as3 KILLED | 8 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-101-smpewpqh
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ai1 KILLED | 5 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-102-sw8w7sfo
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
uo1 KILLED | 12 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-103-nho0geqa
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
uo2 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-104-j4sm5qnw
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ub1 KILLED | 3 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-105-do3jvic2
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
us1 SURVIVED | 0 failed of 116 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmphjka8_wr/pyc-106-ckv0xdd8
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 107
exit 0
```

Mutant base: 116 ids at 649a9ed62687
Mutant rows: 107

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/cmp@+6.1:is-not | a01 | `grep is None` -> `is not None` | KILLED | 21 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| adopts/cmp@+8.1:in | a02 | `grep[1] not in (0, 1)` -> `in` | KILLED | 21 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| adopts/cmp@+10.1:ne | a03 | `grep[1] == 0` -> `!=` | KILLED | 17 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| adopts/cmp@+10.1:le | a04 | `grep[1] == 0` -> `<=` | SURVIVED | none |
| adopts/cmp@+10.1:ge | a05 | `grep[1] == 0` -> `>=` | SURVIVED | none |
| adopts/test@+11.1:negate | a06 | `if m` (ADOPT_PATH) -> `if not m` | KILLED | 17 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| adopts/or@+17.1:swap | a07 | `show is None or show[1] != 0` (HEAD show) -> `and` | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/opnd@+17.1:drop | a08 | drop `show is None` (HEAD show) | SURVIVED | none |
| adopts/cmp@+17.1:is-not | a09 | `show is None` -> `is not None` (HEAD show) | KILLED | 17 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| adopts/opnd@+17.2:drop | a10 | drop `show[1] != 0` (HEAD show) | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/cmp@+17.2:eq | a11 | `show[1] != 0` -> `==` | KILLED | 17 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| adopts/cmp@+17.2:lt | a12 | `show[1] != 0` -> `<` | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/cmp@+17.2:gt | a13 | `show[1] != 0` -> `>` | SURVIVED | none |
| adopts/cmp@+18.1:is-not | a14 | exit text `show is None` -> `is not None` | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/cmp@+23.1:is-not | a15 | `sha is None` (BAD_LINE) -> `is not None` | KILLED | 17 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| adopts/cmp@+27.1:not-in | a16 | `sha in seen` -> `not in` | KILLED | 15 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/cmp@+31.1:in | a17 | `sha not in walked` -> `in` | KILLED | 15 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/or@+35.1:swap | a18 | c3 `or ... or` -> `and ... and` | KILLED | test_adopt_t7_covered_unit_not_untracked, test_adopt_t7b_failed_diff_tree_not_untracked, test_adopt_t8_non_code_unit_not_untracked |
| adopts/opnd@+35.1:drop | a19 | c3 drop `files is None` | KILLED | test_adopt_t7b_failed_diff_tree_not_untracked |
| adopts/cmp@+35.1:is-not | a20 | c3 `files is None` -> `is not None` | KILLED | 10 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/opnd@+35.2:drop | a21 | c3 drop `not [code files]` | KILLED | test_adopt_t8_non_code_unit_not_untracked |
| adopts/not@+35.1:drop | a22 | c3 `not [code files]` -> `[code files]` | KILLED | 10 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/test@+35.1:negate | a23 | c3 comprehension `if _is_code(...)` -> `if not` | KILLED | test_adopt_t8_non_code_unit_not_untracked |
| adopts/opnd@+36.1:drop | a24 | c3 drop `any(_open_at(...))` | KILLED | test_adopt_t7_covered_unit_not_untracked |
| adopts/test@+36.1:negate | a25 | c3 `if m` (STEP_FILE) -> `if not m` | KILLED | 10 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/cmp@+38.1:is-not | a26 | `code is None` (c4 gate) -> `is not None` | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t7b_failed_diff_tree_not_untracked, test_adopt_t9_added_after_close |
| adopts/cmp@+39.1:is-not | a27 | `changes is None` -> `is not None` | KILLED | 9 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/and@+41.1:swap | a28 | `files is not None and path in files` -> `or` | SURVIVED | none |
| adopts/opnd@+41.1:drop | a29 | drop `files is not None` | SURVIVED | none |
| adopts/cmp@+41.1:is | a30 | `files is not None` -> `is None` | KILLED | 7 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/opnd@+41.2:drop | a31 | drop `path in files` | SURVIVED | none |
| adopts/cmp@+41.2:not-in | a32 | `path in files` -> `not in` | KILLED | 7 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/and@+44.1:swap | a33 | `sha in now and sha not in before` -> `or` | SURVIVED | none |
| adopts/opnd@+44.1:drop | a34 | drop `sha in now` | SURVIVED | none |
| adopts/cmp@+44.1:not-in | a35 | `sha in now` -> `not in` | KILLED | 8 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/opnd@+44.2:drop | a36 | drop `sha not in before` | SURVIVED | none |
| adopts/cmp@+44.2:in | a37 | `sha not in before` -> `in` | KILLED | 7 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/or@+46.1:swap | a38 | c4 `added is None or not _open_at` -> `and` | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| adopts/opnd@+46.1:drop | a39 | drop `added is None` | SURVIVED | none |
| adopts/cmp@+46.1:is-not | a40 | `added is None` -> `is not None` | KILLED | 7 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/opnd@+46.2:drop | a41 | drop `not _open_at(...)` | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| adopts/not@+46.1:drop | a42 | `not _open_at(...)` -> `_open_at(...)` | KILLED | 9 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/cmp@+48.1:is | a43 | `code is not None` (REFUSED) -> `is None` | KILLED | 15 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| adopts/cmp@+52.1:is-not | a44 | `cleared is None` -> `is not None` | KILLED | 5 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/and@+54.1:swap | a45 | `audit is not None and audit[1] == 0` -> `or` | SURVIVED | none |
| adopts/opnd@+54.1:drop | a46 | drop `audit is not None` | SURVIVED | none |
| adopts/cmp@+54.1:is | a47 | `audit is not None` -> `is None` | KILLED | 5 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/opnd@+54.2:drop | a48 | drop `audit[1] == 0` | SURVIVED | none |
| adopts/cmp@+54.2:ne | a49 | `audit[1] == 0` -> `!=` | KILLED | 5 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/cmp@+54.2:le | a50 | `audit[1] == 0` -> `<=` | SURVIVED | none |
| adopts/cmp@+54.2:ge | a51 | `audit[1] == 0` -> `>=` | SURVIVED | none |
| adopts/and@+55.1:swap | a52 | `bool(verdicts) and ... == "PASS"` -> `or` | KILLED | 4 ids, first test_adopt_t15_any_passing_adopter_clears, test_adopt_t1_open_item_keeps_entry_and_exit_1 |
| adopts/opnd@+55.1:drop | a53 | drop `bool(verdicts)` | KILLED | test_adopt_t15_any_passing_adopter_clears, test_adopt_t1_open_item_keeps_entry_and_exit_1, test_adopt_t3b_07_without_a1_line_is_adopted |
| adopts/opnd@+55.2:drop | a54 | drop `verdicts[-1].upper() == "PASS"` | KILLED | test_adopt_t2_t3_cleared_only_at_last_a1_pass |
| adopts/cmp@+55.1:ne | a55 | `== "PASS"` -> `!=` | KILLED | 5 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| adopts/test@+56.1:negate | a56 | `if cleared` -> `if not cleared` | KILLED | 7 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| untracked_changes/cmp@+5.1:is-not | u01 | no-git probe `is None` -> `is not None` | KILLED | 40 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/or@+8.1:swap | u02 | `walked or _walk(cutoff)` -> `and` | KILLED | 5 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t16_git_grep_or_show_failure_not_checked |
| untracked_changes/opnd@+8.1:drop | u03 | drop `walked` | KILLED | test_adopt_t13_shallow_never_cleared, test_adopt_t7b_failed_diff_tree_not_untracked, test_failed_diff_tree_is_an_entry_not_none |
| untracked_changes/opnd@+8.2:drop | u04 | drop `_walk(cutoff)` | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked, test_empty_shallow_file_is_today_path |
| untracked_changes/test@+9.1:negate | u05 | `if error` -> `if not error` | KILLED | 48 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/cmp@+13.1:is-not | u06 | `files is None` -> `is not None` | KILLED | 27 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/test@+16.1:negate | u07 | `if _is_code(...)` -> `if not` | KILLED | 21 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/not@+17.1:drop | u08 | `if not code` -> `if code` | KILLED | 22 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/test@+19.1:negate | u09 | `if m` (STEP_FILE) -> `if not m` | KILLED | 24 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/not@+20.1:drop | u10 | `not any(...)` -> `any(...)` | KILLED | 18 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/test@+22.1:negate | u11 | `if below` -> `if not below` | KILLED | 35 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/not@+24.1:drop | u12 | `if not entries` (below) -> `if entries` | KILLED | test_adopt_t13_shallow_never_cleared, test_shallow_boundary_below_cutoff_entries_unconfirmed |
| untracked_changes/test@+28.1:negate | u13 | `isinstance(got[0], str)` -> `not` | KILLED | 19 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/or@+32.1:swap | u14 | `"; ".join(rows) or "none"` -> `and` | KILLED | 18 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/opnd@+32.1:drop | u15 | drop `"; ".join(rows)` | KILLED | 16 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| untracked_changes/opnd@+32.2:drop | u16 | drop `"none"` | KILLED | test_adopt_t0_no_line_is_none, test_adopt_t11_uncommitted_line_is_not_read, test_adopt_t12_fenced_indented_lowercase_ignored |
| untracked_changes/test@+35.1:negate | u17 | `if any(... CLEARED)` -> `if not` | KILLED | 21 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/cmp@+35.1:ne | u18 | `state == "CLEARED"` -> `!=` | KILLED | 6 ids, first test_adopt_t13_shallow_never_cleared, test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| untracked_changes/cmp@+37.1:ne | u19 | `state == "ADOPTED"` -> `!=` | KILLED | test_adopt_t1_open_item_keeps_entry_and_exit_1, test_adopt_t2_t3_cleared_only_at_last_a1_pass, test_adopt_t3b_07_without_a1_line_is_adopted |
| untracked_changes/test@+38.1:negate | u20 | `if ids` -> `if not ids` | KILLED | 16 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| untracked_changes/not@+39.1:drop | u21 | `if not kept` -> `if kept` | KILLED | 28 ids, first test_adopt_t0_no_line_is_none, test_adopt_t10_legacy_item_added_after_close |
| M1 | M1 | no fullmatch (`.match`) | KILLED | test_adopt_t12_fenced_indented_lowercase_ignored |
| M2 | M2 | no unit check (c2) | KILLED | test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6_second_parent_commit_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit |
| M3 | M3 | no untracked check (c3) | KILLED | test_adopt_t7_covered_unit_not_untracked, test_adopt_t7b_failed_diff_tree_not_untracked, test_adopt_t8_non_code_unit_not_untracked |
| M4 | M4 | no forgery check (c4 `_open_at`) | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| M5 | M5 | clear on `not _open_at` instead of last PASS | SURVIVED | none |
| M6 | M6 | read request.md candidates and text from the working tree, not HEAD | KILLED | 4 ids, first test_adopt_t11_uncommitted_line_is_not_read, test_adopt_t16_git_grep_or_show_failure_not_checked |
| M7 | M7 | ADOPTED drops the entry (exit 1 gone) | KILLED | test_adopt_t1_open_item_keeps_entry_and_exit_1, test_adopt_t2_t3_cleared_only_at_last_a1_pass, test_adopt_t3b_07_without_a1_line_is_adopted |
| M8 | M8 | shallow `below` adopts/clears | KILLED | test_adopt_t13_shallow_never_cleared, test_shallow_boundary_below_cutoff_entries_unconfirmed |
| M9 | M9 | c4 takes the first adding unit | KILLED | test_adopt_t9_added_after_close |
| M10 | M10 | grep exit 2 read as no candidates | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| M11 | M11 | REFUSED not in the exit code | KILLED | 5 ids, first test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit |
| M12 | M12 | clear needs every adopter PASS | KILLED | test_adopt_t15_any_passing_adopter_clears |
| M13 | M13 | fence/comment filter removed | KILLED | test_adopt_t12_fenced_indented_lowercase_ignored |
| C1 | C1 | CLAUDE.md drops `templates/` | KILLED | test_claude_md_names_code_paths |
| C2 | C2 | CLAUDE.md adds `data/` | KILLED | test_claude_md_names_code_paths |
| C3 | C3 | CODE_PATHS gains `data/` | KILLED | test_claude_md_names_code_paths, test_untracked_from_is_fixed |
| C4 | C4 | duplicate `Code paths:` line (second line a copy prefix) | KILLED | test_claude_md_names_code_paths |
| C5 | C5 | CLAUDE.md emptied (mutants.py replaces text, it cannot delete a file) | KILLED | test_claude_md_names_code_paths |
| ao1 | ao1 | adopts NOT LISTED other-call: `dict(units)` -> `dict()` | KILLED | 12 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| ao2 | ao2 | adopts NOT LISTED other-call: `_adopt_set(c^1)` -> `set()` | SURVIVED | none |
| ao3 | ao3 | adopts NOT LISTED other-call: `_open_at(f"{added}^1")` -> `_open_at(added)` | KILLED | test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| ao4 | ao4 | adopts NOT LISTED other-call: c3 `_open_at(f"{sha}^1")` -> `_open_at(sha)` | SURVIVED | none |
| as1 | as1 | adopts NOT LISTED subscript: ADOPT_PATH `m[1]` -> `m[0]` | KILLED | 17 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t12_fenced_indented_lowercase_ignored |
| as2 | as2 | adopts NOT LISTED subscript: `verdicts[-1]` -> `verdicts[0]` | KILLED | test_adopt_t2_t3_cleared_only_at_last_a1_pass |
| as3 | as3 | adopts NOT LISTED subscript: REFUSED `sha[:7]` -> `sha[:8]` | KILLED | 8 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t5_unknown_sha_not_a_unit |
| ai1 | ai1 | adopts NOT LISTED int-constant: `(0, 1)` -> `(0, 2)` | KILLED | 5 ids, first test_adopt_t0_no_line_is_none, test_adopt_t11_uncommitted_line_is_not_read |
| uo1 | uo1 | untracked_changes NOT LISTED other-call: `adopts(units)` -> `adopts([])` | KILLED | 12 ids, first test_adopt_t10_legacy_item_added_after_close, test_adopt_t13_shallow_never_cleared |
| uo2 | uo2 | untracked_changes NOT LISTED other-call: `_not_checked(error[0])` -> `error[0]` | SURVIVED | none |
| ub1 | ub1 | untracked_changes NOT LISTED binop: `text + (ADOPTED suffix)` -> `text` | KILLED | test_adopt_t1_open_item_keeps_entry_and_exit_1, test_adopt_t2_t3_cleared_only_at_last_a1_pass, test_adopt_t3b_07_without_a1_line_is_adopted |
| us1 | us1 | untracked_changes NOT LISTED subscript: `error[1]` -> `False` | SURVIVED | none |

Outcomes (`grep -c` on the table): 86 KILLED, 21 SURVIVED, 0 ERROR. BASE exit 0 with 116 ids; every row ran the same 116 ids (no IDS CHANGED). Plan rows: M1-M4, M6-M13 and C1-C5 KILLED; M5 SURVIVED (below). us1 and uo2 survive here because their killing tests are outside this selection; run 2 re-runs both with a wider selection.

Mutants, run 2 (us1, uo2 only; same commit, rows file `/home/claude/scratchpad/i2-148-r1-me3g45f8/gen/rows2.json` = those two rows of rows.json). Command (00:56:06 to 00:57:18 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/mutants.py --ref 649a9ed --rows /home/claude/scratchpad/i2-148-r1-me3g45f8/gen/rows2.json --paths tests/test_pipeline_check.py -k "loud or cutoff or untracked or shallow or walk" --deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items --scratch /home/claude/scratchpad/i2-148-r1-me3g45f8/mut --timeout 300`, exit 0. Whole runner output:
```
REF 649a9ed = 649a9ed6268744e96a0ecaadb444f38ccc62364e
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 649a9ed62687:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == 649a9ed62687:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 649a9ed62687:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 3cf6b463a674ed20a86571c671068de0667b48b0b3ab2197dc3fde7de08210d2 == 649a9ed62687:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k loud or cutoff or untracked or shallow or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmpz_mc7idn/pyc-base-jse04wka
BASE exit 0 | 96 ids | 649a9ed62687 | 96 passed, 0 skipped
uo2 SURVIVED | 0 failed of 96 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmpz_mc7idn/pyc-0-9ohtwaf0
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
us1 KILLED | 3 failed of 96 ids | ENV True /home/claude/scratchpad/i2-148-r1-me3g45f8/mut/tmpz_mc7idn/pyc-1-vtvlda_2
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_full_repo_fails
    FAILED tests.test_pipeline_check::test_merge_base_failure_is_loud
    FAILED tests.test_pipeline_check::test_research_code_cutoff_missing_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 2
exit 0
```

Mutant base: 96 ids at 649a9ed62687
Mutant rows: 2

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| uo2 | uo2 | untracked_changes NOT LISTED other-call: `_not_checked(error[0])` -> `error[0]` | SURVIVED | none |
| us1 | us1 | untracked_changes NOT LISTED subscript: `error[1]` -> `False` | KILLED | test_cutoff_missing_in_full_repo_fails, test_merge_base_failure_is_loud, test_research_code_cutoff_missing_not_checked |

Survivors (a survivor is a finding, not a pass). After run 2, us1 is KILLED (by test_cutoff_missing_in_full_repo_fails, test_merge_base_failure_is_loud, test_research_code_cutoff_missing_not_checked); 20 remain:
- Equivalent (no input reaches a difference):
  - a04 (`grep[1] <= 0`), a05 (`>= 0`): the line runs only for exit 0 or 1 (the line above returns for any other), and `git grep -l` prints nothing on exit 1, so `splitlines()` of the output is `[]` either way.
  - a13 (`show[1] > 0`), a50 (`audit[1] <= 0`), a51 (`>= 0`): a git exit code is never negative, so `> 0` is `!= 0` and `<= 0` is `== 0`; for a51, a failed `git show` prints to stderr only, so `_a1_results("")` is `[]`, as with the real test.
  - a45 (`audit is not None or audit[1] == 0`), a48 (drop `audit[1] == 0`): same reason as a51 (failed show: empty stdout, no verdicts).
  - a31 (drop `path in files`): a unit that does not touch request.md has the same Adopts set at `c` and `c^1`, so it is never an adding unit; the filter only saves git calls.
  - a34 (drop `sha in now`): HEAD holds the line, so the last unit touching the file where the SHA was absent before must add it (else a later unit would add it and be last); the result is the same unit.
- Crash only, on a state the fixtures do not build (fails loud, not open): a08 and a46 (drop `show is None` / `audit is not None`) crash with TypeError only when `_git` returns None in the middle of a run (git gone after `untracked_changes` checked it). a28 and a29 (`files is not None` swapped or dropped in c4) crash only when a unit whose diff-tree failed sits beside a valid adoption; no fixture has both.
- Plan gaps on lines item 148 added (written back to I1 in Deviations; not fixed here):
  - a33 (`sha in now or sha not in before`), a36 (drop `sha not in before`), ao2 (`_adopt_set(c^1)` -> `set()`): no fixture edits request.md again after the adding unit while the line stays. Each mutant then takes that later edit as the adding unit, so an edit made after the item closes would turn a valid adoption into ADDED_AFTER_CLOSE.
  - a39 (drop `added is None`): no fixture has a valid c2/c3 SHA with no adding unit (the line already in request.md at the cutoff). The mutant reads `_open_at("None^1", ID)` as open and adopts.
  - M5 (`cleared = not _open_at("HEAD", item)`): no fixture has a last `A1 result:` word other than PASS or FAIL. `_open_at` reads such a 07 as closed and the mutant clears; c5 requires PASS.
  - ao4 (c3 `_open_at(sha, ...)` instead of `sha^1`): no fixture has a unit that adds code, a step file and that item's closing 07 together.
  - uo2 (`_not_checked(error[0])` -> `error[0]`): no test reads the ADOPTS line for a non-shallow walk error (`cutoff ... not in HEAD's history`); the shallow texts are the same either way.

Round-1 check block (`conjuncts.py --check`, item 125), run on this 05 with the tables above in place:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/conjuncts.py scripts/check_pipeline.py adopts --check work/148/05-build-report.md; echo "exit $?"
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
CHECK 56 of 56 listed covered, 0 missing, 0 unknown
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r1-me3g45f8/pyc-k3pdowlc python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes --check work/148/05-build-report.md; echo "exit $?"
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
CHECK 21 of 21 listed covered, 0 missing, 0 unknown
exit 0
```

## Test output (round 2, pasted)

### Round 2 build
Send-back: work/148/06-verification.md round 1 (I3 FAIL, 3aed559), problems 1-2; plan: work/148/04-build-plan.md `## Round 2` (I1, FIT WITH CHANGES, 1c65737). Branch daily-fixes/2026-12-07, HEAD at round 2 start `1c65737fa2ed6e5f13919df20937707ccc1b39ee` (1c65737, contains 649a9ed and I3's 06). Only tests/test_pipeline_check.py changes outside work/ and logs/; scripts/check_pipeline.py, CLAUDE.md and work/148/request.md are byte-equal to 649a9ed (check 1). Order: this `### Round 2 build` part and the test file in one commit with `scripts/commit_step.py` (0 log lines), then `scripts/mutants.py --ref <that sha>`, then the rest of this section, the full suite and the log line.

Changes (tests/test_pipeline_check.py; 8 new test ids and one assert; expected texts are 04 R2-C1/R2-C2's, written as the plan gives them, none adjusted):
- R2-C1, after `test_adopt_t16_git_grep_or_show_failure_not_checked`, each `@NO_GIT`: `test_adopt_k_g1_request_edit_after_close_keeps_cleared` (k-G1), `test_adopt_k_g2_no_adding_unit_refused` (k-G2, in-process, `walked=([(u, ["config/x.json"]), (k, None)], None, None)`), `test_adopt_k_g3_last_a1_word_not_pass` (k-G3, leg 1 `BLOCKED` with exit 1, leg 2 lowercase `pass` with no exit assert), `test_adopt_k_g4_unit_closing_its_item_is_covered` (k-G4).
- G5: in `test_cutoff_missing_in_full_repo_fails`, after its first `_untracked` leg, `code, _, adopt = _adopts(repo, "0" * 40)` and `assert adopt.startswith("ADOPTS: not checked (cutoff 0000000 not in HEAD's history"), adopt`.
- R2-C2, in-process on T16's setup (inlined in each test; no new helper, as 04 lists only existing ones), each first asserting the control `(f"none{note}", False, (f"151 {u[:7]} CLEARED", False))`, legs separated by `monkeypatch.undo()` + `monkeypatch.chdir(repo)`: `test_adopt_k_n1_head_request_read_failed_not_checked` (legs None, `("", -9)`), `test_adopt_k_n2_unreadable_07_never_clears` (legs None, PASS text with -9, PASS text with 128), `test_adopt_k_n3_grep_exit_1_output_ignored`, `test_adopt_k_n4_c4_reads_only_request_md_units` (B and Q commits after P, `B in dict(units)` and `Q in dict(units)` asserted on `cp._walk(cutoff)[0]`, legs a and b as 04).
- Nothing else changes (no helper, docstring or code edit).

File listing (items 123/128), from the repo root before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
1
$ git diff --stat
 tests/test_pipeline_check.py | 163 +++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 163 insertions(+)
```
1 file changed, made by this round; no listed path from another item. Log field: `1 files changed`.

Environment (RI-015, item 107), pyc dir made by the mkdtemp command (prefix `pyc-`) inside this round's scratch dir; every python3 command of this round carried both variables:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2-88tcwi77/pyc-8i60rohb python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i2-148-r2-88tcwi77/pyc-8i60rohb
```

Check 1 (code unchanged), run before the build commit against HEAD 1c65737 (the build commit adds no code change; re-run at the build sha below):
```
$ git diff --stat 649a9ed HEAD -- scripts/check_pipeline.py CLAUDE.md work/148/request.md; echo "diff exit $?"
diff exit 0
```

Check 2 (RI-008):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2-88tcwi77/pyc-8i60rohb python3.11 -m py_compile tests/test_pipeline_check.py; echo "py_compile exit $?"
py_compile exit 0
```

Check 3 (04 expects 31 passed: round 1's 22, the 8 new tests and test_cutoff_missing_in_full_repo_fails):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2-88tcwi77/pyc-8i60rohb python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "adopt or claude_md or cutoff_missing_in_full"
...............................                                          [100%]
31 passed, 817 deselected in 12.73s
```

Connectivity (round 2): no new function, rule or helper; each new test is collected by the mutant selection (`adopt` / `cutoff` in its name). Missing-data grep: `grep -rnE "<pattern>" ccbot/ | wc -l` printed `38`, `git diff --stat HEAD -- ccbot/ config/` printed nothing (0 new or changed hits under ccbot/); the same pattern on the added lines of tests/test_pipeline_check.py (`git diff -U0 HEAD -- tests/test_pipeline_check.py | grep -nE "^\+.*(<pattern>)"`) printed nothing (grep exit 1); the 014 check `grep -nE "^\+.*(: (float|int) = [0-9]|TODO|FIXME| > | < )"` on the same added lines printed nothing (grep exit 1).

### Round 2 mutants, suite and checks
Restart note: the worker restarts killed two long runs of this round. The suite was run once in full (below). I2's mutant run at b2025b0 was killed after 52 of its 108 rows (a01-a52) and printed no `ROWS` line, so its output is not used as a result here; its partial output stays in `/home/claude/scratchpad/i2-148-r2b-mdru0x0v/mut.out`. The orchestrator ran the other 56 rows (part B, chunks 0-5) and then re-ran rows a01-a52 to complete outputs (part A, chunks A0-A5), all with the same runner, ref, selection, `--deselect`, timeout and bytecode guard. Each of the 108 rows appears in exactly one pasted chunk and none is missing (totals below). Each chunk has one fenced output, its own `Mutant base:` and `Mutant rows:` lines copied from its BASE and ROWS lines, and one table (see Deviations, round 2, item 9).
Scratch dirs: I2's killed run in `/home/claude/scratchpad/i2-148-r2b-mdru0x0v` (I2, mkdtemp), parts A and B in `/home/claude/scratchpad/orch-148-r2-gtosb_x_` (the orchestrator's, its outputs read only), the part A paste and totals in `/home/claude/scratchpad/i2-148-r2-4knl_zkv` (I2, mkdtemp, item 097 form; built by `gen/build_a.py` there, spliced by `gen/splice.py`), and this paperwork in `/home/claude/scratchpad/i2-148-r2c-wuoyjzmh` (I2, mkdtemp; tables built by `gen/build.py` there). Those two dirs were made by mkdtemp with prefixes `i2-148-r2b-` / `i2-148-r2c-`, which item 097's name form (`i2-<ID>-r<round>-`) refuses. So both were copied byte-for-byte (`cp -a`, then `diff -r` printed nothing) into the new mkdtemp dir `/home/claude/scratchpad/i2-148-r2-_l9y6s2g` (`part-a/`, `paperwork/`), and that dir is the `Scratch dir:` line above. The paths printed in the pasted outputs are the original ones, left as printed.

Check 1 at the build sha:
```
$ git diff --stat 649a9ed b2025b0 -- scripts/check_pipeline.py CLAUDE.md work/148/request.md; echo "diff exit $?"
diff exit 0
```

Bytecode guard (item 107): the pyc dirs of I2's killed run and of this paperwork (the line for parts A and B, which are the results, is the orchestrator's, quoted in Part A and Part B):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2b-mdru0x0v/pyc-x20wgwc5 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i2-148-r2b-mdru0x0v/pyc-x20wgwc5
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2c-wuoyjzmh/pyc-yw5jt4dm python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratchpad/i2-148-r2c-wuoyjzmh/pyc-yw5jt4dm
```

Conjunct keys (item 125), unchanged from part A's run (`/home/claude/scratchpad/i2-148-r2b-mdru0x0v/conj.out`, byte-equal to this re-run):
```
$ python3 scripts/conjuncts.py scripts/check_pipeline.py adopts
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
exit 0
$ python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
exit 0
```

Part A (orchestrator re-run of the 52 rows a01-a52 that I2's killed run had covered, 9 per chunk, last chunk 7; same ref, runner `/home/claude/scratch/runchunk.sh`, selection, `--deselect`, timeout and bytecode guard as part B). Rows files `/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA0.json` to `chunkA5.json` (subsets of rows.json); each chunk run with `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/orch-148-r2-gtosb_x_/pyc-rhwsa3ip` and `--scratch /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA<n>`; bytecode guard line from the orchestrator: `True /home/claude/scratchpad/orch-148-r2-gtosb_x_/pyc-rhwsa3ip`. Each output is pasted whole (the `exit` line is appended by the script). Tables built by `/home/claude/scratchpad/i2-148-r2-4knl_zkv/gen/build_a.py`.

Chunk A0 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA0.out`, 168 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-base-_j3dhqvj
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a01 KILLED | 30 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-0-47wpe9ok
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a02 KILLED | 30 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-1-757kj79x
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a03 KILLED | 25 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-2-4zkt2j_j
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a04 SURVIVED | 0 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-3-dtpgt9v6
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a05 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-4-yee5i72o
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a06 KILLED | 25 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-5-bktpbwfe
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a07 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-6-emc2sudo
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a08 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-7-qlt_xpih
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a09 KILLED | 25 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA0/tmpr31xx2gm/pyc-8-a0bwxuqb
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 9
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 9

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/cmp@+6.1:is-not | a01 | `grep is None` -> `is not None` | KILLED | 30 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+8.1:in | a02 | `grep[1] not in (0, 1)` -> `in` | KILLED | 30 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+10.1:ne | a03 | `grep[1] == 0` -> `!=` | KILLED | 25 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+10.1:le | a04 | `grep[1] == 0` -> `<=` | SURVIVED | none |
| adopts/cmp@+10.1:ge | a05 | `grep[1] == 0` -> `>=` | KILLED | test_adopt_k_n3_grep_exit_1_output_ignored |
| adopts/test@+11.1:negate | a06 | `if m` (ADOPT_PATH) -> `if not m` | KILLED | 25 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/or@+17.1:swap | a07 | `show is None or show[1] != 0` (HEAD show) -> `and` | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked, test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/opnd@+17.1:drop | a08 | drop `show is None` (HEAD show) | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked |
| adopts/cmp@+17.1:is-not | a09 | `show is None` -> `is not None` (HEAD show) | KILLED | 25 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |

Chunk A1 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA1.out`, 135 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-base-36l57oon
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a10 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-0-deeflnyl
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a11 KILLED | 25 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-1-c3j1wgee
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a12 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-2-g3d9m8zi
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a13 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-3-_vflz9ke
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a14 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-4-w1_gz3z3
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a15 KILLED | 25 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-5-x6dakoqq
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a16 KILLED | 23 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-6-fy047jjb
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a17 KILLED | 23 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-7-tfncqyf7
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a18 KILLED | 4 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA1/tmpnbpf_lfr/pyc-8-dtwdqdxr
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 9
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 9

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/opnd@+17.2:drop | a10 | drop `show[1] != 0` (HEAD show) | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked, test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/cmp@+17.2:eq | a11 | `show[1] != 0` -> `==` | KILLED | 25 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+17.2:lt | a12 | `show[1] != 0` -> `<` | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/cmp@+17.2:gt | a13 | `show[1] != 0` -> `>` | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked |
| adopts/cmp@+18.1:is-not | a14 | exit text `show is None` -> `is not None` | KILLED | test_adopt_k_n1_head_request_read_failed_not_checked, test_adopt_t16_git_grep_or_show_failure_not_checked |
| adopts/cmp@+23.1:is-not | a15 | `sha is None` (BAD_LINE) -> `is not None` | KILLED | 25 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+27.1:not-in | a16 | `sha in seen` -> `not in` | KILLED | 23 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+31.1:in | a17 | `sha not in walked` -> `in` | KILLED | 23 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/or@+35.1:swap | a18 | c3 `or ... or` -> `and ... and` | KILLED | 4 ids, first test_adopt_k_g4_unit_closing_its_item_is_covered, test_adopt_t7_covered_unit_not_untracked |

Chunk A2 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA2.out`, 107 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-base-ipcglo95
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a19 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-0-lobb8nku
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a20 KILLED | 17 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-1-wf2tni82
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a21 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-2-7fn_pwlx
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a22 KILLED | 17 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-3-m7khd0x8
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a23 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-4-to5rne4r
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a24 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-5-pqmmo4wb
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a25 KILLED | 18 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-6-jpbh35ua
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a26 KILLED | 4 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-7-oaz4oox_
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a27 KILLED | 16 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA2/tmp8p0cc__x/pyc-8-f0vdchcq
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 9
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 9

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/opnd@+35.1:drop | a19 | c3 drop `files is None` | KILLED | test_adopt_t7b_failed_diff_tree_not_untracked |
| adopts/cmp@+35.1:is-not | a20 | c3 `files is None` -> `is not None` | KILLED | 17 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/opnd@+35.2:drop | a21 | c3 drop `not [code files]` | KILLED | test_adopt_t8_non_code_unit_not_untracked |
| adopts/not@+35.1:drop | a22 | c3 `not [code files]` -> `[code files]` | KILLED | 17 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/test@+35.1:negate | a23 | c3 comprehension `if _is_code(...)` -> `if not` | KILLED | test_adopt_k_g2_no_adding_unit_refused, test_adopt_t8_non_code_unit_not_untracked |
| adopts/opnd@+36.1:drop | a24 | c3 drop `any(_open_at(...))` | KILLED | test_adopt_k_g4_unit_closing_its_item_is_covered, test_adopt_t7_covered_unit_not_untracked |
| adopts/test@+36.1:negate | a25 | c3 `if m` (STEP_FILE) -> `if not m` | KILLED | 18 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+38.1:is-not | a26 | `code is None` (c4 gate) -> `is not None` | KILLED | 4 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_t10_legacy_item_added_after_close |
| adopts/cmp@+39.1:is-not | a27 | `changes is None` -> `is not None` | KILLED | 16 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |

Chunk A3 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA3.out`, 79 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-base-paljzxo7
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a28 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-0-218fmi5t
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a29 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-1-_fmox7qk
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a30 KILLED | 14 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-2-y6crj0me
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a31 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-3-_ju684bi
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a32 KILLED | 13 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-4-mixh42hq
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a33 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-5-xp6zy818
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a34 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-6-y5f8yqlv
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a35 KILLED | 14 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-7-gzn_sshj
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a36 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA3/tmpl57a3wb1/pyc-8-93_arb5h
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 9
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 9

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/and@+41.1:swap | a28 | `files is not None and path in files` -> `or` | KILLED | test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/opnd@+41.1:drop | a29 | drop `files is not None` | KILLED | test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+41.1:is | a30 | `files is not None` -> `is None` | KILLED | 14 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/opnd@+41.2:drop | a31 | drop `path in files` | KILLED | test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/cmp@+41.2:not-in | a32 | `path in files` -> `not in` | KILLED | 13 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/and@+44.1:swap | a33 | `sha in now and sha not in before` -> `or` | KILLED | test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/opnd@+44.1:drop | a34 | drop `sha in now` | KILLED | test_adopt_k_n4_c4_reads_only_request_md_units |
| adopts/cmp@+44.1:not-in | a35 | `sha in now` -> `not in` | KILLED | 14 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/opnd@+44.2:drop | a36 | drop `sha not in before` | KILLED | test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_n4_c4_reads_only_request_md_units |

Chunk A4 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA4.out`, 112 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-base-1gwdbx3j
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a37 KILLED | 13 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-0-n1xt0zoq
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a38 KILLED | 3 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-1-bwgag35g
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a39 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-2-yipoc3ow
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a40 KILLED | 14 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-3-sf97ww5z
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a41 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-4-1j8kub_w
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a42 KILLED | 15 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-5-8hzfwz9t
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a43 KILLED | 23 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-6-m1cxtvdm
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a44 KILLED | 11 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-7-s6xorl17
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a45 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA4/tmp6czwt_0c/pyc-8-xkmekm3p
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 9
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 9

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/cmp@+44.2:in | a37 | `sha not in before` -> `in` | KILLED | 13 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/or@+46.1:swap | a38 | c4 `added is None or not _open_at` -> `and` | KILLED | test_adopt_k_g2_no_adding_unit_refused, test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| adopts/opnd@+46.1:drop | a39 | drop `added is None` | KILLED | test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+46.1:is-not | a40 | `added is None` -> `is not None` | KILLED | 14 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/opnd@+46.2:drop | a41 | drop `not _open_at(...)` | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| adopts/not@+46.1:drop | a42 | `not _open_at(...)` -> `_open_at(...)` | KILLED | 15 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/cmp@+48.1:is | a43 | `code is not None` (REFUSED) -> `is None` | KILLED | 23 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| adopts/cmp@+52.1:is-not | a44 | `cleared is None` -> `is not None` | KILLED | 11 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/and@+54.1:swap | a45 | `audit is not None and audit[1] == 0` -> `or` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |

Chunk A5 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunkA5.out`, 57 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-base-746qfi6z
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a46 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-0-5ayuvzuv
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a47 KILLED | 11 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-1-3_u6i6tb
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a48 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-2-0dgompqr
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a49 KILLED | 11 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-3-yh06wo0f
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a50 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-4-sr1tbchh
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a51 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-5-sxy7sgvg
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a52 KILLED | 6 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mutA5/tmpoj6w3eva/pyc-6-_39hckho
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 7
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 7

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/opnd@+54.1:drop | a46 | drop `audit is not None` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/cmp@+54.1:is | a47 | `audit is not None` -> `is None` | KILLED | 11 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/opnd@+54.2:drop | a48 | drop `audit[1] == 0` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/cmp@+54.2:ne | a49 | `audit[1] == 0` -> `!=` | KILLED | 11 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/cmp@+54.2:le | a50 | `audit[1] == 0` -> `<=` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/cmp@+54.2:ge | a51 | `audit[1] == 0` -> `>=` | KILLED | test_adopt_k_n2_unreadable_07_never_clears |
| adopts/and@+55.1:swap | a52 | `bool(verdicts) and ... == "PASS"` -> `or` | KILLED | 6 ids, first test_adopt_k_g3_last_a1_word_not_pass, test_adopt_k_n2_unreadable_07_never_clears |

Part B (orchestrator, the 56 rows not run in part A, 10 per chunk; same ref, runner, selection, `--deselect` and timeout). Rows files `/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk0.json` to `chunk5.json` (subsets of part A's rows.json); each chunk run by `/home/claude/scratch/runchunk.sh <n>` with `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/orch-148-r2-gtosb_x_/pyc-rhwsa3ip` and `--scratch /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut<n>`; bytecode guard line from the orchestrator: `True /home/claude/scratchpad/orch-148-r2-gtosb_x_/pyc-rhwsa3ip`. Each output is pasted whole (the `exit` line is appended by the script).

Chunk 0 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk0.out`, 249 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-base-mibbr625
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
a53 KILLED | 4 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-0-shcjboeh
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a54 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-1-w3f3gyvd
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a55 KILLED | 11 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-2-z3_y5n3s
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
a56 KILLED | 13 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-3-vlmixddh
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u01 KILLED | 69 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-4-zc1a68cq
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t13b_no_git
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_full_repo_fails
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_shallow_clone_not_checked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[CHECKLIST-FROM-1]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[CHECKLIST-FROM]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[LOG_CHECK-FROM-1]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[LOG_CHECK-FROM]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[SUITE-FROM-1]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[SUITE-FROM]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[VERDICT-FROM-1]
    FAILED tests.test_pipeline_check::test_from_cutoff_boundary[VERDICT-FROM]
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_i2_tests_field_cutoff
    FAILED tests.test_pipeline_check::test_malformed_shallow_line_real_git_not_checked
    FAILED tests.test_pipeline_check::test_merge_base_failure_is_loud
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM-1]
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_rows_cutoff_boundary[FROM-1]
    FAILED tests.test_pipeline_check::test_mutant_rows_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_non_utf8_shallow_line_no_traceback
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_read_or_unnamed_heading_is_not_stray[N3-below-cutoff]
    FAILED tests.test_pipeline_check::test_research_code_cutoff_missing_not_checked
    FAILED tests.test_pipeline_check::test_round_build_heading_is_incomplete[098-below-cutoff]
    FAILED tests.test_pipeline_check::test_round_build_heading_is_incomplete[099-at-cutoff]
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_scratch_dir_cutoff_boundary[FROM-1]
    FAILED tests.test_pipeline_check::test_scratch_dir_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_in_linked_worktree
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_shallow_boundary_on_second_parent_not_checked
    FAILED tests.test_pipeline_check::test_stray_round_heading_is_incomplete[P1-at-cutoff-092]
    FAILED tests.test_pipeline_check::test_suite_below_cutoff_not_checked
    FAILED tests.test_pipeline_check::test_uncommitted_step_in_shallow_clone
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u02 KILLED | 11 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-5-1paaib0o
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_merge_base_failure_is_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u03 KILLED | 4 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-6-oiwop26m
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u04 KILLED | 7 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-7-2_52dcmv
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_merge_base_failure_is_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u05 KILLED | 62 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-8-sdov_alp
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_full_repo_fails
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_shallow_clone_not_checked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_inbox_shallow_clone_not_checked
    FAILED tests.test_pipeline_check::test_malformed_shallow_line_real_git_not_checked
    FAILED tests.test_pipeline_check::test_malformed_shallow_real_git_nothing_none
    FAILED tests.test_pipeline_check::test_merge_base_failure_is_loud
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_non_utf8_shallow_line_no_traceback
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_research_code_cutoff_missing_not_checked
    FAILED tests.test_pipeline_check::test_rule_gate_cutoff_boundary[TESTS_FORMAT@incomplete_tests_gate-FROM]
    FAILED tests.test_pipeline_check::test_rule_gate_cutoff_boundary[TIMED@incomplete_timed_gate-FROM]
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_in_linked_worktree
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_shallow_boundary_on_second_parent_not_checked
    FAILED tests.test_pipeline_check::test_shallow_docs_only_orphan_exit_0
    FAILED tests.test_pipeline_check::test_shallow_exact_tests_entry_stays_incomplete
    FAILED tests.test_pipeline_check::test_shallow_fold_held_unknown_keeps_own_error
    FAILED tests.test_pipeline_check::test_shallow_gated_entries_not_checked
    FAILED tests.test_pipeline_check::test_shallow_merged_refs_fold_to_one_line
    FAILED tests.test_pipeline_check::test_shallow_other_agent_format_entry_stays
    FAILED tests.test_pipeline_check::test_shallow_three_readers_not_checked
    FAILED tests.test_pipeline_check::test_shallow_uncommitted_step_stays_incomplete
    FAILED tests.test_pipeline_check::test_stash_entry_with_bad_shallow_is_never_none
    FAILED tests.test_pipeline_check::test_tests_gate_not_entered_below_cutoff
    FAILED tests.test_pipeline_check::test_uncommitted_step_in_shallow_clone
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u06 KILLED | 35 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut0/tmp3c8afp23/pyc-9-cvon6sd8
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 10
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 10

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| adopts/opnd@+55.1:drop | a53 | drop `bool(verdicts)` | KILLED | 4 ids, first test_adopt_k_n2_unreadable_07_never_clears, test_adopt_t15_any_passing_adopter_clears |
| adopts/opnd@+55.2:drop | a54 | drop `verdicts[-1].upper() == "PASS"` | KILLED | test_adopt_k_g3_last_a1_word_not_pass, test_adopt_t2_t3_cleared_only_at_last_a1_pass |
| adopts/cmp@+55.1:ne | a55 | `== "PASS"` -> `!=` | KILLED | 11 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| adopts/test@+56.1:negate | a56 | `if cleared` -> `if not cleared` | KILLED | 13 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| untracked_changes/cmp@+5.1:is-not | u01 | no-git probe `is None` -> `is not None` | KILLED | 69 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/or@+8.1:swap | u02 | `walked or _walk(cutoff)` -> `and` | KILLED | 11 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_n1_head_request_read_failed_not_checked |
| untracked_changes/opnd@+8.1:drop | u03 | drop `walked` | KILLED | 4 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_t13_shallow_never_cleared |
| untracked_changes/opnd@+8.2:drop | u04 | drop `_walk(cutoff)` | KILLED | 7 ids, first test_adopt_k_n1_head_request_read_failed_not_checked, test_adopt_k_n2_unreadable_07_never_clears |
| untracked_changes/test@+9.1:negate | u05 | `if error` -> `if not error` | KILLED | 62 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/cmp@+13.1:is-not | u06 | `files is None` -> `is not None` | KILLED | 35 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |

Chunk 1 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk1.out`, 273 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-base-5gqcxx0u
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
u07 KILLED | 28 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-0-h__nlkwr
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u08 KILLED | 29 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-1-0gaagg39
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u09 KILLED | 32 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-2-f1col5h6
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_gated_entries_not_checked
    FAILED tests.test_pipeline_check::test_shallow_uncommitted_step_stays_incomplete
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u10 KILLED | 24 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-3-rpagdgrv
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u11 KILLED | 46 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-4-6f2s27_q
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_rule_gate_cutoff_boundary[TESTS_FORMAT@incomplete_tests_gate-FROM]
    FAILED tests.test_pipeline_check::test_rule_gate_cutoff_boundary[TIMED@incomplete_timed_gate-FROM]
    FAILED tests.test_pipeline_check::test_rule_not_seen_shallow_and_no_git
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_shallow_gated_entries_not_checked
    FAILED tests.test_pipeline_check::test_shallow_merged_refs_fold_to_one_line
    FAILED tests.test_pipeline_check::test_shallow_three_readers_not_checked
    FAILED tests.test_pipeline_check::test_shallow_uncommitted_step_stays_incomplete
    FAILED tests.test_pipeline_check::test_tests_gate_not_entered_below_cutoff
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u12 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-5-0d99lv9k
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u13 KILLED | 27 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-6-ze1u60a5
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u14 KILLED | 26 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-7-eei6gvrd
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u15 KILLED | 24 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-8-doqyhk61
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u16 KILLED | 4 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut1/tmprlt2in4h/pyc-9-cy7d6edw
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 10
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 10

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| untracked_changes/test@+16.1:negate | u07 | `if _is_code(...)` -> `if not` | KILLED | 28 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/not@+17.1:drop | u08 | `if not code` -> `if code` | KILLED | 29 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/test@+19.1:negate | u09 | `if m` (STEP_FILE) -> `if not m` | KILLED | 32 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/not@+20.1:drop | u10 | `not any(...)` -> `any(...)` | KILLED | 24 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_g3_last_a1_word_not_pass |
| untracked_changes/test@+22.1:negate | u11 | `if below` -> `if not below` | KILLED | 46 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/not@+24.1:drop | u12 | `if not entries` (below) -> `if entries` | KILLED | test_adopt_t13_shallow_never_cleared, test_shallow_boundary_below_cutoff_entries_unconfirmed |
| untracked_changes/test@+28.1:negate | u13 | `isinstance(got[0], str)` -> `not` | KILLED | 27 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/or@+32.1:swap | u14 | `"; ".join(rows) or "none"` -> `and` | KILLED | 26 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/opnd@+32.1:drop | u15 | drop `"; ".join(rows)` | KILLED | 24 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/opnd@+32.2:drop | u16 | drop `"none"` | KILLED | 4 ids, first test_adopt_k_n3_grep_exit_1_output_ignored, test_adopt_t0_no_line_is_none |

Chunk 2 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk2.out`, 144 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-base-rg4pns75
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
u17 KILLED | 28 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-0-8k4qoln6
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u18 KILLED | 12 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-1-2r50f2c7
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u19 KILLED | 5 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-2-5i_ubo6i
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u20 KILLED | 20 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-3-kab1ex9a
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
u21 KILLED | 37 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-4-r4hp3m6m
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_completed_item_note_with_config_is_untracked
    FAILED tests.test_pipeline_check::test_empty_shallow_file_is_today_path
    FAILED tests.test_pipeline_check::test_failed_diff_tree_is_an_entry_not_none
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_merge_bringing_untracked_commit_is_flagged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
    FAILED tests.test_pipeline_check::test_py_added_to_completed_item_is_untracked
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
    FAILED tests.test_pipeline_check::test_shallow_boundary_inside_walk_not_checked
    FAILED tests.test_pipeline_check::test_unrelated_root_in_full_clone_stays_loud
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M1 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-5-a7jbsz6m
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M2 KILLED | 3 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-6-49qnqjix
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M3 KILLED | 4 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-7-tvhj7lxw
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M4 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-8-41aoykc8
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M5 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut2/tmp5zxxswey/pyc-9-b00rijvs
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 10
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 10

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| untracked_changes/test@+35.1:negate | u17 | `if any(... CLEARED)` -> `if not` | KILLED | 28 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| untracked_changes/cmp@+35.1:ne | u18 | `state == "CLEARED"` -> `!=` | KILLED | 12 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g3_last_a1_word_not_pass |
| untracked_changes/cmp@+37.1:ne | u19 | `state == "ADOPTED"` -> `!=` | KILLED | 5 ids, first test_adopt_k_g3_last_a1_word_not_pass, test_adopt_k_n2_unreadable_07_never_clears |
| untracked_changes/test@+38.1:negate | u20 | `if ids` -> `if not ids` | KILLED | 20 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_g3_last_a1_word_not_pass |
| untracked_changes/not@+39.1:drop | u21 | `if not kept` -> `if kept` | KILLED | 37 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| M1 | M1 | no fullmatch (`.match`) | KILLED | test_adopt_t12_fenced_indented_lowercase_ignored |
| M2 | M2 | no unit check (c2) | KILLED | test_adopt_t5_unknown_sha_not_a_unit, test_adopt_t6_second_parent_commit_not_a_unit, test_adopt_t6b_cutoff_sha_not_a_unit |
| M3 | M3 | no untracked check (c3) | KILLED | 4 ids, first test_adopt_k_g4_unit_closing_its_item_is_covered, test_adopt_t7_covered_unit_not_untracked |
| M4 | M4 | no forgery check (c4 `_open_at`) | KILLED | test_adopt_t10_legacy_item_added_after_close, test_adopt_t9_added_after_close |
| M5 | M5 | clear on `not _open_at` instead of last PASS | KILLED | test_adopt_k_g3_last_a1_word_not_pass |

Chunk 3 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk3.out`, 58 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE CLAUDE.md sha256 45019dcbf448e86c7c39a82d3d02e832646b5c085abcefdf8e16c0340392300a == b2025b06f6f2:CLAUDE.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-base-3fyazb57
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
M6 KILLED | 6 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-0-g8btz7vz
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_git_call_census
    FAILED tests.test_pipeline_check::test_read_census
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M7 KILLED | 5 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-1-cgyi4gb8
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M8 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-2-ebm711tn
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_shallow_boundary_below_cutoff_entries_unconfirmed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M9 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-3-8s0s7por
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M10 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-4-b7angmsh
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M11 KILLED | 7 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-5-zckdp2du
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M12 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-6-wp3rsyd0
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M13 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-7-dr28s4nl
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
M14 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-8-0b4la054
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
C1 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut3/tmp31kpjkf8/pyc-9-va7udje_
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
ROWS 10
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 10

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| M6 | M6 | read request.md candidates and text from the working tree, not HEAD | KILLED | 6 ids, first test_adopt_k_n1_head_request_read_failed_not_checked, test_adopt_k_n3_grep_exit_1_output_ignored |
| M7 | M7 | ADOPTED drops the entry (exit 1 gone) | KILLED | 5 ids, first test_adopt_k_g3_last_a1_word_not_pass, test_adopt_k_n2_unreadable_07_never_clears |
| M8 | M8 | shallow `below` adopts/clears | KILLED | test_adopt_t13_shallow_never_cleared, test_shallow_boundary_below_cutoff_entries_unconfirmed |
| M9 | M9 | c4 takes the first adding unit | KILLED | test_adopt_t9_added_after_close |
| M10 | M10 | grep exit 2 read as no candidates | KILLED | test_adopt_t16_git_grep_or_show_failure_not_checked |
| M11 | M11 | REFUSED not in the exit code | KILLED | 7 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_g4_unit_closing_its_item_is_covered |
| M12 | M12 | clear needs every adopter PASS | KILLED | test_adopt_t15_any_passing_adopter_clears |
| M13 | M13 | fence/comment filter removed | KILLED | test_adopt_t12_fenced_indented_lowercase_ignored |
| M14 | M14 | c5 `.upper()` dropped (case-sensitive PASS) | KILLED | test_adopt_k_g3_last_a1_word_not_pass |
| C1 | C1 | CLAUDE.md drops `templates/` | KILLED | test_claude_md_names_code_paths |

Chunk 4 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk4.out`, 87 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE CLAUDE.md sha256 45019dcbf448e86c7c39a82d3d02e832646b5c085abcefdf8e16c0340392300a == b2025b06f6f2:CLAUDE.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-base-k5kl5imu
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
C2 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-0-u9e9aw7r
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
C3 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-1-42ix53sm
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
    FAILED tests.test_pipeline_check::test_untracked_from_is_fixed
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
C4 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-2-up0fijp7
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
C5 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-3-bzinqj4k
    FAILED tests.test_pipeline_check::test_claude_md_names_code_paths
RESTORED CLAUDE.md sha256 45019dcbf448
ao1 KILLED | 20 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-4-4trol1nz
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao2 KILLED | 2 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-5-piqt8o0g
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao3 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-6-_dr5rakz
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ao4 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-7-xy2v9rxc
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
as1 KILLED | 25 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-8-jdqc898e
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t12_fenced_indented_lowercase_ignored
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t4_short_and_uppercase_sha_bad_line
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
as2 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut4/tmp881fesw9/pyc-9-27c8xlvm
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 10
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 10

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| C2 | C2 | CLAUDE.md adds `data/` | KILLED | test_claude_md_names_code_paths |
| C3 | C3 | CODE_PATHS gains `data/` | KILLED | test_claude_md_names_code_paths, test_untracked_from_is_fixed |
| C4 | C4 | duplicate `Code paths:` line (second line a copy prefix) | KILLED | test_claude_md_names_code_paths |
| C5 | C5 | CLAUDE.md emptied (mutants.py replaces text, it cannot delete a file) | KILLED | test_claude_md_names_code_paths |
| ao1 | ao1 | adopts NOT LISTED other-call: `dict(units)` -> `dict()` | KILLED | 20 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| ao2 | ao2 | adopts NOT LISTED other-call: `_adopt_set(c^1)` -> `set()` | KILLED | test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_n4_c4_reads_only_request_md_units |
| ao3 | ao3 | adopts NOT LISTED other-call: `_open_at(f"{added}^1")` -> `_open_at(added)` | KILLED | test_adopt_t14_fix_merged_as_merge_commit_self_covers |
| ao4 | ao4 | adopts NOT LISTED other-call: c3 `_open_at(f"{sha}^1")` -> `_open_at(sha)` | KILLED | test_adopt_k_g4_unit_closing_its_item_is_covered |
| as1 | as1 | adopts NOT LISTED subscript: ADOPT_PATH `m[1]` -> `m[0]` | KILLED | 25 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| as2 | as2 | adopts NOT LISTED subscript: `verdicts[-1]` -> `verdicts[0]` | KILLED | test_adopt_t2_t3_cleared_only_at_last_a1_pass |

Chunk 5 (`/home/claude/scratchpad/orch-148-r2-gtosb_x_/chunk5.out`, 69 lines):
```
REF b2025b0 = b2025b06f6f234a18d30a8a6e7d6a497dbed1311
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == b2025b06f6f2:pyproject.toml
FILE scripts/check_pipeline.py sha256 e6d8eef07363fbd4edf690ba762aa68123c23bcc58d8ee5eaa420031fd118d10 == b2025b06f6f2:scripts/check_pipeline.py
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == b2025b06f6f2:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 5319f92cacd2e3d2b6a9d64a79dbf006a9c18f82612c183d58830af04981a413 == b2025b06f6f2:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k adopt or claude_md or untracked or step_file_covers or completed_item_note or merge_bringing or shallow or diff_tree or below or census or unrelated_root or full_clone or 053 or loud or cutoff or walk --deselect=tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-base-znx8kp2s
BASE exit 0 | 152 ids | b2025b06f6f2 | 152 passed, 0 skipped
as3 KILLED | 10 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-0-8k_k_b0p
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t5_unknown_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6_second_parent_commit_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t6b_cutoff_sha_not_a_unit
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ai1 KILLED | 7 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-1-mnhmg4m0
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_t0_no_line_is_none
    FAILED tests.test_pipeline_check::test_adopt_t11_uncommitted_line_is_not_read
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_commits_before_cutoff_ignored
    FAILED tests.test_pipeline_check::test_full_clone_same_graph_unchanged
    FAILED tests.test_pipeline_check::test_new_item_step_file_covers_code
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
uo1 KILLED | 20 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-2-1tnky8ye
    FAILED tests.test_pipeline_check::test_adopt_k_g1_request_edit_after_close_keeps_cleared
    FAILED tests.test_pipeline_check::test_adopt_k_g2_no_adding_unit_refused
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_g4_unit_closing_its_item_is_covered
    FAILED tests.test_pipeline_check::test_adopt_k_n1_head_request_read_failed_not_checked
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_k_n3_grep_exit_1_output_ignored
    FAILED tests.test_pipeline_check::test_adopt_k_n4_c4_reads_only_request_md_units
    FAILED tests.test_pipeline_check::test_adopt_t10_legacy_item_added_after_close
    FAILED tests.test_pipeline_check::test_adopt_t13_shallow_never_cleared
    FAILED tests.test_pipeline_check::test_adopt_t14_fix_merged_as_merge_commit_self_covers
    FAILED tests.test_pipeline_check::test_adopt_t15_any_passing_adopter_clears
    FAILED tests.test_pipeline_check::test_adopt_t16_git_grep_or_show_failure_not_checked
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
    FAILED tests.test_pipeline_check::test_adopt_t7_covered_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t7b_failed_diff_tree_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t8_non_code_unit_not_untracked
    FAILED tests.test_pipeline_check::test_adopt_t9_added_after_close
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
uo2 KILLED | 1 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-3-wh2i6vwo
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_full_repo_fails
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ub1 KILLED | 5 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-4-qi91otl3
    FAILED tests.test_pipeline_check::test_adopt_k_g3_last_a1_word_not_pass
    FAILED tests.test_pipeline_check::test_adopt_k_n2_unreadable_07_never_clears
    FAILED tests.test_pipeline_check::test_adopt_t1_open_item_keeps_entry_and_exit_1
    FAILED tests.test_pipeline_check::test_adopt_t2_t3_cleared_only_at_last_a1_pass
    FAILED tests.test_pipeline_check::test_adopt_t3b_07_without_a1_line_is_adopted
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
us1 KILLED | 3 failed of 152 ids | ENV True /home/claude/scratchpad/orch-148-r2-gtosb_x_/mut5/tmpr3ry8hfp/pyc-5-kw7svxty
    FAILED tests.test_pipeline_check::test_cutoff_missing_in_full_repo_fails
    FAILED tests.test_pipeline_check::test_merge_base_failure_is_loud
    FAILED tests.test_pipeline_check::test_research_code_cutoff_missing_not_checked
RESTORED scripts/check_pipeline.py sha256 e6d8eef07363
ROWS 6
exit 0
```

Mutant base: 152 ids at b2025b06f6f2
Mutant rows: 6

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| as3 | as3 | adopts NOT LISTED subscript: REFUSED `sha[:7]` -> `sha[:8]` | KILLED | 10 ids, first test_adopt_k_g2_no_adding_unit_refused, test_adopt_k_g4_unit_closing_its_item_is_covered |
| ai1 | ai1 | adopts NOT LISTED int-constant: `(0, 1)` -> `(0, 2)` | KILLED | 7 ids, first test_adopt_k_n3_grep_exit_1_output_ignored, test_adopt_t0_no_line_is_none |
| uo1 | uo1 | untracked_changes NOT LISTED other-call: `adopts(units)` -> `adopts([])` | KILLED | 20 ids, first test_adopt_k_g1_request_edit_after_close_keeps_cleared, test_adopt_k_g2_no_adding_unit_refused |
| uo2 | uo2 | untracked_changes NOT LISTED other-call: `_not_checked(error[0])` -> `error[0]` | KILLED | test_cutoff_missing_in_full_repo_fails |
| ub1 | ub1 | untracked_changes NOT LISTED binop: `text + (ADOPTED suffix)` -> `text` | KILLED | 5 ids, first test_adopt_k_g3_last_a1_word_not_pass, test_adopt_k_n2_unreadable_07_never_clears |
| us1 | us1 | untracked_changes NOT LISTED subscript: `error[1]` -> `False` | KILLED | test_cutoff_missing_in_full_repo_fails, test_merge_base_failure_is_loud, test_research_code_cutoff_missing_not_checked |

Totals over A + B (computed by build_a.py from the twelve chunk outputs A0-A5 and 0-5): 108 rows run of 108 in rows.json, 107 KILLED, 1 SURVIVED (a04), other outcomes 0, rows not run: none.

Survivor: a04 only. It is the one equivalent 04 R2-C4 names:

equivalent: adopts/cmp@+10.1:le the line runs only when grep[1] is 0 or 1 (L2451 returns for every other exit, None and negative codes included), and on {0, 1} grep[1] <= 0 is the same test as grep[1] == 0

Against 04 Tests and checks (round 2): BASE exit 0 with 152 ids in all seven runs; every key row is KILLED except a04; M1-M14, C1-C5 and all 12 hand rows are KILLED, uo2 and us1 included in the one selection. Newly KILLED compared with round 1 (as 04 expects): a05, a08, a13, a28, a29, a31, a33, a34, a36, a39, a45, a46, a48, a50, a51, ao2, ao4, uo2, M5, M14. No crash-only row survives (R2-C3), and no round 1 equivalent other than a04 survives (R2-C4).

NOT LISTED kinds with n > 0 (items 114, 125), round 1's reasons copied here because only the last run section is read; changed only for `.upper` (now hand row M14, 04 R2-C4) and for uo2/us1 (now in the one selection):
- `adopts` other-call 25: hand rows ao1 (`dict(units)`), ao2 (`_adopt_set(f"{c}^1", path)`), ao3 (`_open_at(f"{added}^1", item)`), ao4 (c3 `_open_at(f"{sha}^1", ...)`), M14 (`.upper`). The other 20 calls: the five `_git` calls are pinned by `test_git_call_census` and by a01-a14/a44-a51 and M6/M10 (their results); `sorted`, `set`, `map`, `splitlines`, `dict`/`seen.add`, `rows.append` (x3), `by_sha.setdefault(...).append`, `_adopt_rows`, `_is_code`, `any`, `_a1_results`, `bool`, `_adopt_set(c, path)`: none: each feeds a value whose keys are rows above (a06, a15-a25, a33-a37, a52-a56, as1-as3) and every T fixture asserts the whole ADOPTS line, so a changed call shows in that text.
- `adopts` subscript 15: as1 (ADOPT_PATH `m[1]`), as2 (`verdicts[-1]`), as3 (`sha[:7]` in REFUSED); the rest (`grep[1]` x3, `grep[0]`, `show[1]`, `show[0]`, `walked[sha]`, `m[1]` in c3, `audit[0]`, `audit[1]`, `sha[:7]` in the state row, `m[1]` ADOPT_PATH group): none: each sits inside a keyed comparison or a whole-line assert (a01-a14, a25, a45-a51, T1/T2 exact text).
- `adopts` int-constant 19: ai1 (`(0, 1)` -> `(0, 2)`); the rest are the subscript indices above and `:7`; none: same reason.
- `untracked_changes` other-call 26: uo1 (`adopts(units)`), uo2 (`_not_checked(error[0])`); the rest are on lines item 053/079 wrote (`_git`, `_note`, `_parts`, `_walk`, `_is_code`, `sorted`, `map`, `any`, `_open_at`, `entries.append` x2, `join` x3, `_below_text` x2, `len` x2) or are `isinstance` (u13), `by_sha.get` (M12/u17), `kept.append` (M7/ub1), `_not_checked(_below_text(...))` (T13 leg 2 asserts the whole tuple): none: unchanged logic or covered by the named rows.
- `untracked_changes` subscript 7: us1 (`error[1]`); `error[0]` x2, `got[0]`, `c[:7]` x2, `m[1]`: none: whole-text asserts in T13, T16 and the 079 tests.
- `untracked_changes` binop 5: ub1 (`text + (ADOPTED suffix)`); `"none" + note` x2, the 053 suffix concatenation, `+ note`: none: whole-line asserts (T2, T5, T0).
- `untracked_changes` int-constant 7: the `[:7]`/`[0]`/`[1]` indices above; none: same.

Round-2 check block (`conjuncts.py --check`, item 125), run on this 05 with the tables above in place; both exit 0:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2c-wuoyjzmh/pyc-yw5jt4dm python3 scripts/conjuncts.py scripts/check_pipeline.py adopts --check work/148/05-build-report.md; echo "exit $?"
adopts/cmp@+6.1:is-not grep is None
adopts/cmp@+8.1:in grep[1] not in (0, 1)
adopts/cmp@+10.1:ne grep[1] == 0
adopts/cmp@+10.1:le grep[1] == 0
adopts/cmp@+10.1:ge grep[1] == 0
adopts/test@+11.1:negate m
adopts/or@+17.1:swap show is None or show[1] != 0
adopts/opnd@+17.1:drop show is None
adopts/cmp@+17.1:is-not show is None
adopts/opnd@+17.2:drop show[1] != 0
adopts/cmp@+17.2:eq show[1] != 0
adopts/cmp@+17.2:lt show[1] != 0
adopts/cmp@+17.2:gt show[1] != 0
adopts/cmp@+18.1:is-not show is None
adopts/cmp@+23.1:is-not sha is None
adopts/cmp@+27.1:not-in sha in seen
adopts/cmp@+31.1:in sha not in walked
adopts/or@+35.1:swap files is None or not [f for f in files if _is_code(f, CODE_PATHS)] \ or any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/opnd@+35.1:drop files is None
adopts/cmp@+35.1:is-not files is None
adopts/opnd@+35.2:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/not@+35.1:drop not [f for f in files if _is_code(f, CODE_PATHS)]
adopts/test@+35.1:negate _is_code(f, CODE_PATHS)
adopts/opnd@+36.1:drop any(_open_at(f"{sha}^1", m[1]) for m in map(STEP_FILE.match, files) if m)
adopts/test@+36.1:negate m
adopts/cmp@+38.1:is-not code is None
adopts/cmp@+39.1:is-not changes is None
adopts/and@+41.1:swap files is not None and path in files
adopts/opnd@+41.1:drop files is not None
adopts/cmp@+41.1:is files is not None
adopts/opnd@+41.2:drop path in files
adopts/cmp@+41.2:not-in path in files
adopts/and@+44.1:swap sha in now and sha not in before
adopts/opnd@+44.1:drop sha in now
adopts/cmp@+44.1:not-in sha in now
adopts/opnd@+44.2:drop sha not in before
adopts/cmp@+44.2:in sha not in before
adopts/or@+46.1:swap added is None or not _open_at(f"{added}^1", item)
adopts/opnd@+46.1:drop added is None
adopts/cmp@+46.1:is-not added is None
adopts/opnd@+46.2:drop not _open_at(f"{added}^1", item)
adopts/not@+46.1:drop not _open_at(f"{added}^1", item)
adopts/cmp@+48.1:is code is not None
adopts/cmp@+52.1:is-not cleared is None
adopts/and@+54.1:swap audit is not None and audit[1] == 0
adopts/opnd@+54.1:drop audit is not None
adopts/cmp@+54.1:is audit is not None
adopts/opnd@+54.2:drop audit[1] == 0
adopts/cmp@+54.2:ne audit[1] == 0
adopts/cmp@+54.2:le audit[1] == 0
adopts/cmp@+54.2:ge audit[1] == 0
adopts/and@+55.1:swap bool(verdicts) and verdicts[-1].upper() == "PASS"
adopts/opnd@+55.1:drop bool(verdicts)
adopts/opnd@+55.2:drop verdicts[-1].upper() == "PASS"
adopts/cmp@+55.1:ne verdicts[-1].upper() == "PASS"
adopts/test@+56.1:negate cleared
NOT LISTED other-call 25
NOT LISTED subscript 15
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 19
CONJUNCTS 56
CHECK 56 of 56 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2c-wuoyjzmh/pyc-yw5jt4dm python3 scripts/conjuncts.py scripts/check_pipeline.py untracked_changes --check work/148/05-build-report.md; echo "exit $?"
untracked_changes/cmp@+5.1:is-not _git("rev-parse", "HEAD") is None
untracked_changes/or@+8.1:swap walked or _walk(cutoff)
untracked_changes/opnd@+8.1:drop walked
untracked_changes/opnd@+8.2:drop _walk(cutoff)
untracked_changes/test@+9.1:negate error
untracked_changes/cmp@+13.1:is-not files is None
untracked_changes/test@+16.1:negate _is_code(f, CODE_PATHS)
untracked_changes/not@+17.1:drop not code
untracked_changes/test@+19.1:negate m
untracked_changes/not@+20.1:drop not any(_open_at(f"{c}^1", i) for i in items)
untracked_changes/test@+22.1:negate below
untracked_changes/not@+24.1:drop not entries
untracked_changes/test@+28.1:negate isinstance(got[0], str)
untracked_changes/or@+32.1:swap "; ".join(rows) or "none"
untracked_changes/opnd@+32.1:drop "; ".join(rows)
untracked_changes/opnd@+32.2:drop "none"
untracked_changes/test@+35.1:negate any(state == "CLEARED" for _, state in states)
untracked_changes/cmp@+35.1:ne state == "CLEARED"
untracked_changes/cmp@+37.1:ne state == "ADOPTED"
untracked_changes/test@+38.1:negate ids
untracked_changes/not@+39.1:drop not kept
NOT LISTED other-call 26
NOT LISTED subscript 7
NOT LISTED binop 5
NOT LISTED augassign 0
NOT LISTED int-constant 7
CONJUNCTS 21
CHECK 21 of 21 listed covered, 0 missing, 0 unknown
exit 0
```

Full suite, from the repo root at b2025b0's files (01:30:10 to 01:35:08 UTC, `suite.start`/`suite.end`), command `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratchpad/i2-148-r2-88tcwi77/pyc-8i60rohb python3 -m pytest -q`, exit 1. Output `/home/claude/scratchpad/i2-148-r2-88tcwi77/suite.out`; the check_pipeline listing in the failure and the last lines:
```
E         OPEN BRANCHES (not merged into HEAD):
E           origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-05 (3 days)
E           origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (1 days)
E         RULES BRANCH: none
E         ID CLASH: none
E         I3 FAIL: 122, 148
E         A1 FAIL: none
E         LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E         INCOMPLETE: 148 (05 has no 'Suite:' line (item 082))
E         RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E         LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E         LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E         UNTRACKED CHANGE: f98d552 config/plan30k.json config/plan30k_weekly.json tests/test_practice.py ADOPTED (148) (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E         ADOPTS: 148 f98d552 ADOPTED
E         RESEARCH CODE: none
E         REAL-DATA FIELD: none
E         UNCOMMITTED STEP: none
E         STASH: none
E         ORPHAN LOG: none
E         UNREADABLE: none
E         INBOX: none
...
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1705 passed, 1 skipped in 296.03s (0:04:56)
exit 1
```
The one failure is the known `test_repo_pipeline_has_no_skipped_items` (item 071). Its failing lines are `I3 FAIL: 122, 148` (both sent back), `LOOP LIMIT: 122` (another item), `INCOMPLETE: 148 (05 has no 'Suite:' line)` (this section was not yet written), and `UNTRACKED CHANGE: f98d552 ... ADOPTED (148)` with `ADOPTS: 148 f98d552 ADOPTED`, which is the designed state while 148 is open (it clears only at 148's A1 PASS). None is a defect of this build.

Suite: 1 failed, 1705 passed, 1 skipped in 296.03s (0:04:56)

Changed-file count at the end of round 2 (after the build commit b2025b0, before the log commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
It prints 0 because this round's one file (tests/test_pipeline_check.py) is already in the build commit b2025b0; the round's count is the `1` printed before that commit (in `### Round 2 build`). The log field uses it, as round 1 did: `1 files changed`.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat a58ffab -- ccbot/ config/` prints nothing; the build changes scripts/check_pipeline.py, tests/test_pipeline_check.py, CLAUDE.md and work/148/request.md, none of them in TRIGGER or TRIGGER_DIRS)

## plan30k check result (for the person; no config/ or ccbot/ change)
Request item 1, from 03's corrected findings (row numbers are 03's Fact check IDs and Self-check rows). No file under config/ or ccbot/ is changed by this item; any config change is the person's call. Adoption of f98d552 clears the process line (`UNTRACKED CHANGE:`) only. It is not an approval of plan30k.

What matches the plan: both universes, cash 23,500 + 6,500 = 30,000 (S8), max_positions 4/1, frac 0.3/1.0, the monthly defaults (30-45 DTE + 7 d slack, target 0.275), the weekly target 0.225 and 5-9 DTE (V2), earnings_gap_days 70, all 9 names in the 4/5+ quality list, and the bot cannot trade live (P1-M1 to P1-M7).

Tier 1 (changes what the accounts do):
- X1 (corrected by R3): when a core name is called away, the bot does rotate, but on the same scan and to the first passing bench name in list order (USB, MDLZ, PFE, KGC), not to the "best" bench. The called-away core is re-bought only on a later scan when no bench name passed that day. No test pins this (no test uses ASSIGNED_TODAY). Worked example S-X1.
- X3 / S-F3: the weekly account is screened on the monthly chain (spread, OI, delta, EARNINGS against the monthly expiry). With the house-rule earnings estimate (OXY 2027-01-18), OXY passes the earnings/expiry tests on 9 entry days with a 5-9 DTE weekly from 2026-12-07 to 12-23 (Dec 9, 10, 11, 15, 16, 17, 18, 22, 23); it gets NO_EXPIRY on Dec 24 and 28, EARNINGS from Dec 29 and EARNINGS_UNKNOWN from Jan 19. A held OXY that fails the screen gets no new weekly call. KGC (estimate 2027-01-06) fails EARNINGS on every day. Spread/OI/delta: n/a (no snapshot read).
- S-F2: the monthly account opens nothing on any scan from 2026-12-07 until real next_earnings dates are entered: 0 of 8 names pass (every estimate, BAC 12-23 to PFE 01-12, falls inside the window to the Jan 15 monthly; Dec 24 and 28 are NO_EXPIRY; from Dec 29 the Feb 19 expiry has every estimate before it or past). The estimates are the 040 house rule (last + 70 d), not published dates (S-F1).
- X6 (corrected by R3): lots are not "100 sh". Monthly: 2 lots at or below $35.25 and 3 lots at or below $23.50 (S3); weekly: 2 lots at or below $31.50, 3 at or below $21.00 (S6). Bench prices were not read: actual lots n/a.
- X8: KGC is in both accounts (monthly bench, weekly bench) with separate state dirs, so both can hold it at once. Whether the plan allows that is the person's question (UNVERIFIED).

Tier 2 (information):
- X2: "best bench, still 4/5+" is not encoded; bench order is list order; quality.json is the frozen 2026-11-12 list.
- X4: the delta bands are flags only; the bot sells the nearest-target strike inside tolerance (monthly 0.20-0.35, weekly 0.15-0.30), not inside 0.25-0.30 / 0.20-0.25.
- X5: `--variant` defaults to V0 and `--broker` to sim; the configs' "broker" key is read by no ccbot code, and the `_about` run lines give no `--broker webull-paper`.
- X7: the ~$2.5k reserve is not guaranteed: 4 x 7,050 = 28,200 > 23,500; at the test's core prices it is 2,200 (S5).
- X9: plan30k sets a total budget with frac 0.3, unlike the n x per-stock + buffer convention of practice/weekly/quality.
- T2: the new test does not pin the bench list or order, the KGC weekly bench, delta/band/tolerance, DTE, earnings_gap_days, broker, variant or rotation.
- T3: the test prices 62/48/50/53/56 have no source (UNVERIFIED).
- D1: plan date 2026-12-07 per `_about`; the 2026-12-05 date is UNVERIFIED.
- F3 / S-F4 (corrected by R3): with config/holidays.json, 9 Tuesdays in 2026-2028 get a 5-9 DTE weekly (measured above), so weekly entries are not Wed-Fri only; Mondays: 0.

Note for A1 (i): RI-001's guardrail text "Mon/Tue weekly -> None" (logs/recurring-issues.md L20) holds only for the holiday-free `business_days`; with config/holidays.json 9 Tuesdays get a weekly (S-F4, measured above). A1 copies this on main (fix branches do not edit that file, item 036).
Offer to the person (ii): Claude Code Projects can send "Project instructions" (Project settings > Memory, up to 16,000 characters) to every new thread. That is a person-only setting outside the repo; putting the work-item rule there too would add a second layer to the root CLAUDE.md. Nothing is built for it.
(iii) Adoption clears the process line only; it is not approval of plan30k (above).

PR body text (04 map step 8): merge with "Create a merge commit" (squash or rebase drops the self-cover and the cutoff, gap c). After the merge, A1's daily run must show both `UNTRACKED CHANGE: none` and `ADOPTS: 148 f98d552 CLEARED`.

Follow-up offered (04 Rule trace, dropped from this build): an `Adopts:` field in templates/request.md and A1 text naming the ADOPTS line (needs a templates/.claude change, out of this item's scope); a CI workflow running check_pipeline on each PR (03 open question 7, the person's choice).

## Deviations from plan
Code follows 04 Files 1-4. Points where the build had to pick a form 04 does not spell out, or where 04 is incomplete (none changes a rule; I3 to judge):
1. Plan incomplete, forced edits in tests/test_pipeline_check.py: (a) 04 keeps `untracked[0]`/`untracked[1]` working in `main()`, but three existing tests unpack or compare the whole 2-tuple (`test_failed_diff_tree_is_an_entry_not_none`, `test_empty_shallow_file_is_today_path`, `test_merge_base_failure_is_loud`); with 04's third element they now unpack three values or compare `[:2]`, assertions otherwise unchanged. (b) `test_git_call_census` requires every new `_git` call to be listed with a reason ("A new git call adds or bumps one entry"); `("adopts", "_git"): 3` and `("_adopt_set", "_git"): 1` were added and the total 56 -> 60. Without (a) and (b) four existing tests fail.
2. Not-checked text: 04 says walk error -> `not checked (<error text>)` and below -> `not checked (<_below_text>)`, and T13 expects `ADOPTS: not checked (shallow boundary ...)`. The shallow error texts and `_below_text` already start with `not checked (`, so wrapping them gives `not checked (not checked (...`. `_not_checked` keeps a text that starts with `not checked (` and wraps any other (e.g. `not checked (cutoff X not in HEAD's history ...)`). These texts keep UNTRACKED CHANGE's cutoff note, since they are its reason word for word; the ADOPTS line has no cutoff note otherwise (04).
3. Helpers not named in 04: `ADOPT_PATH` (04's `HEAD:work/(\d{3})/request\.md` fullmatch as a constant), `_adopt_rows` (04 step 2), `_adopt_set` (04 step 5's "valid-Adopts set ... a show failure there means an empty set"), `_not_checked` (point 2). A git show failure of a candidate at HEAD prints `not checked (git show HEAD:work/<ID>/request.md failed (exit <n>))` (04: "handled like a grep failure").
4. Tests: T2 and T3 are one test (T3 is T2's repo plus a FAIL line). T16 has a second leg for the git show failure (04 step 2 names that branch; without a fixture its conjunct keys could not be killed). T13 leg 1 uses 079's graph (a) shape (a side branch from the cutoff merged in), because a boundary on a plain chain hides the cutoff and gives the `cutoff ... not in this shallow clone` text instead of a boundary inside the walk.
5. BAD_LINE line number: the 1-based row of `_md_lines`, which drops HTML comments before splitting, so it equals the file line unless a multi-line comment comes before it (single-line comments keep the count, T12). Stated in the docstring.
6. Limit (docstring): a unit whose diff-tree failed is not read for c4. It fails closed (no adding unit -> ADDED_AFTER_CLOSE) and that unit is itself an UNTRACKED CHANGE entry (exit 1).
7. Plan gaps found by the mutants, written back to I1 (not fixed here: the agent rule says stop and write it back, never improvise). Each is a missing fixture for a behaviour 03/04 already state; no rule text changes:
   - G1 (a33, a36, ao2 SURVIVED): c4's "last unit in which the set changed to include this SHA" is pinned only when the line is the last edit of request.md. Suggested fixture: X open adds the line (unit A), X gets A1 PASS, then request.md gets an unrelated edit with the line kept (unit B, after close). Expected: `ADOPTS: X <sha7> CLEARED`, `UNTRACKED CHANGE: none`, exit 0 (B is not an adding unit). This is a real path: a request.md touched after 148's A1 PASS (on the branch or on main) must not turn the adoption into ADDED_AFTER_CLOSE.
   - G2 (a39 SURVIVED): no adding unit found. A line cannot name a unit's SHA before that unit exists, so on a clean walk some unit after the cutoff always adds it; the case is reached only when the adding unit's diff-tree failed (files None, skipped by c4). Suggested in-process fixture (T7b shape): `walked = ([(u, ["config/x.json"]), (k, None)], None, None)` where k is the real commit that added X's line and U is untracked; expected `X <u7> REFUSED ADDED_AFTER_CLOSE`, exit 1. 04 states the rule ("If no such unit exists ... also ADDED_AFTER_CLOSE") but names no fixture.
   - G3 (M5 SURVIVED): 04's mutant M5 has no killing fixture. Suggested: T3b leg with 07 `A1 result: BLOCKED (x)` (last word neither PASS nor FAIL); expected ADOPTED, exit 1 (`_open_at` reads it as closed, so M5 clears it).
   - G4 (ao4 SURVIVED): c3 reads the item at `sha^1`. Suggested: a unit that adds code, X's 01-06 and X's 07 with A1 PASS in one commit (X absent at its parent) is covered; adopting it gives NOT_UNTRACKED. Same rule as untracked_changes (item 053), which has no such fixture either.
   - G5 (uo2 SURVIVED): the ADOPTS line for a full-clone walk error is unasserted. Suggested: add `ADOPTS: not checked (cutoff <c7> not in HEAD's history (squash/rebase or wrong SHA) (cutoff ...))` to test_cutoff_missing_in_full_repo_fails.
   - Crash-only a08, a46 (`_git` None mid-run) and a28, a29 (a failed-diff unit beside a valid adoption): fail loud (TypeError), not open; named for I1, no fixture asked.
8. C5 (04: "delete CLAUDE.md"): scripts/mutants.py only replaces text, so C5 empties the file (anchor = whole file); the test fails on it (no `Code paths:` line). The "file absent" case itself is a FileNotFoundError in `read_text` (not run as a mutant).

Round 2:
9. Mutants split A + B (worker restarts; not a plan change). I2's run at b2025b0 was killed after 52 rows (a01-a52) and printed no `ROWS` line. The orchestrator ran the other 56 rows as part B (chunks 0-5) and then re-ran a01-a52 at b2025b0 to complete outputs as part A (chunks A0-A5, ROWS 9, 9, 9, 9, 9, 7, each exit 0), with the same runner, selection, `--deselect`, timeout and bytecode guard. Part A now pastes those six outputs whole, each with `Mutant base:` / `Mutant rows:` copied from its BASE / ROWS lines, so every base marker has its rows marker (items 122, 124). The killed run is named only in prose, as it gave no complete output. Its 52 per-row outcomes match the re-run (a04 SURVIVED, the other 51 KILLED). Totals: 108 of 108 rows, 107 KILLED, 1 SURVIVED (a04, the equivalent 04 R2-C4 names).

Changed-file count at the end of the round (after the build commit 649a9ed, before the log commit):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
It prints 0 because this round's three files are already in the build commit 649a9ed (items 053/124: code is committed together with 05 before the mutants run). The round's count is the one printed before that commit (`3`, in Changes made); the log field uses it, as items 134-146 did.

## Recurring issues checked
Read logs/recurring-issues.md before the build; checked this output against each OPEN or ESCALATED entry and the GUARDED ones 04 names:
- RI-001 (ESCALATED): the one filter this item adds (Adopts selector) has a dated measured count, 1 eligible SHA of 1 entry (check 4); S-F4 was computed with the bot's code (9 Tuesdays, 0 Mondays); the S-F2/S-F3 counts are report-only and labelled as 03's traces.
- RI-007 (ESCALATED): this item. Both guardrails built: the Adopts rule (exit 1 until A1 PASS) and the root CLAUDE.md with its drift test. Code, tests, CLAUDE.md, request.md and this 05 are in one commit (no UNTRACKED CHANGE for the build).
- RI-014 (OPEN): T13 both legs; ADOPTS is never CLEARED in a shallow clone; check 4 ran on a full clone.
- RI-016 (OPEN): mutants ran through scripts/mutants.py at the build commit with `--deselect tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`; BASE exit 0, sha256 lines and ids pasted.
- RI-017 (OPEN): CLAUDE.md has no HTML comment (asserted by the drift test); this 05 adds none; no edit to logs/recurring-issues.md, templates/ or .claude/.
- RI-002 (GUARDED): grep/show failures are never "none"; an absent or unreadable 07 is never PASS (T3b, T16); missing-data grep above.
- RI-008 (GUARDED): python3.11 py_compile exit 0.
- RI-012 (GUARDED): `.fullmatch` only for ADOPT_LINE and ADOPT_PATH; negative fixtures T4, T12.
- RI-015 (GUARDED): every python3 command carried PYTHONDONTWRITEBYTECODE=1 and PYTHONPYCACHEPREFIX; `True <pyc dir>` pasted above the mutants.
- RI-018 (GUARDED): the step-6 assert sits before the exit-code branch, so the known 122 failure does not hide it (check 3 fails on it).
RI-007: guardrail built (148: Adopts rule + root CLAUDE.md + drift test); GUARDED when 148 is merged as a merge commit and A1's daily run on main prints `UNTRACKED CHANGE: none` and `ADOPTS: 148 f98d552 CLEARED`. Note for A1's wording: CLAUDE.md is advice to threads, not enforcement; the check that fails is the daily detection plus adoption.
RI-001: ESCALATED, unchanged by this build; note (i) in the plan30k section for A1 (the "Mon/Tue weekly -> None" text holds only without holidays).
