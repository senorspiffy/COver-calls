# 05 Build report - 139
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt

Round 2 (I2, 2026-12-01). Built from 04 round 1 plus its "## Round 2" section (round 2 wins). Base: 2b4de4e (branch daily-fixes/2026-11-30; it moved from 596a56f to 2b4de4e during this build by another item's A1 commit, which adds only `logs/audit/2026-12-01-136.md` and `work/136/07-audit-task.md`: `git diff --stat 596a56f 2b4de4e` printed those 2 files, 169 insertions). The round 1 draft (`/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r1-d1yawb56/draft`, made by round 1 I2) was copied in and checked against 04; I wrote nothing into that dir.

## Changes made (file: what changed)
- `tests/md_comment_fixture_8c9d8b3_recurring_issues.md` (new): `git show 8c9d8b3:logs/recurring-issues.md > tests/md_comment_fixture_8c9d8b3_recurring_issues.md` (exact bytes; gate C5 below).
- `tests/test_md_comments.py` (new): module docstring (rule, scanner (i)-(vi), strict choices, not-checked forms, BOM, scope, known gap; round 2 adds to (iii) that a backticked `-->` still closes); `OPENER`, `HEADING`, `TEMPLATE_HEADING`; helpers `_lines`, `comment_scan`, `message`, `hidden_headings`, `scope_files`, `scan_paths`, `load_fixture`; tests `test_repo_markdown_comments_closed`, `test_scope_pins`, `test_claude_md_dirs_in_scope`, `test_scope_ignores_worktrees`, `test_ri_headings_visible`, `test_hidden_heading_fixture`, `test_heading_after_code_span_closer` (C8), `test_8c9d8b3_copy_fails_at_line_6`, `test_closer_dropped_from_head_copy_hides_headings` (C7), `test_scan_fixture[...]` (04's ids plus `sorted_first` (the M17 hand fixture), `closer_in_code_span` (C8), and 7 mutant-row fixtures, Deviation 2), `test_message_format`, `test_scan_paths_reports_every_file` (Deviation 2), `test_missing_inputs[unreadable|empty_dir|no_ri_file|fixture_missing]`.
- No other file. RI-017 in logs/recurring-issues.md is A1's (item 036; C11 note below).

## Pre-build checks (pasted)
```
$ git fetch origin; echo "fetch exit $?"
fetch exit 0
$ git rev-parse --is-shallow-repository
false
$ git config --get-all remote.origin.fetch
+refs/heads/*:refs/remotes/origin/*
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-azvebdzj python3 scripts/check_pipeline.py   (exit 1; lines kept)
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
  origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
RULES BRANCH: none
I3 FAIL: 122
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verif[...]
STASH: none
SKIPPED: none
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-azvebdzj python3 scripts/check_pipeline.py --added '^(def _read|def _shown|FENCE_OPEN|_UNREAD)' -- scripts/check_pipeline.py; echo "exit $?"
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
origin/daily-fixes/2026-11-26: k = 0 (bases 1686ae2)
exit 0
```
k = 0 on both open branches: no open branch changes a name this test imports.

Fixture gate (C5), on the stored file (each value matches 03 step 1, the orchestrator's 8c9d8b3 gate and 04 round 2's draft values):
```
$ git show 8c9d8b3:logs/recurring-issues.md > tests/md_comment_fixture_8c9d8b3_recurring_issues.md; echo "show exit $?"
show exit 0
$ sha256sum tests/md_comment_fixture_8c9d8b3_recurring_issues.md
9fdf2ecae3e99fb7f98b55a51b61080d45d93c4ce6c2213769a7d81be2dad55d  tests/md_comment_fixture_8c9d8b3_recurring_issues.md
$ wc -l tests/md_comment_fixture_8c9d8b3_recurring_issues.md
175 tests/md_comment_fixture_8c9d8b3_recurring_issues.md
$ grep -c -- '-->' tests/md_comment_fixture_8c9d8b3_recurring_issues.md
0
$ grep -n '^ \{0,3\}<!--' tests/md_comment_fixture_8c9d8b3_recurring_issues.md | head -2
6:<!-- Entry format:
$ grep -c -- '<!--' tests/md_comment_fixture_8c9d8b3_recurring_issues.md
1
$ grep -c APP_SECRET tests/md_comment_fixture_8c9d8b3_recurring_issues.md
0
$ cmp tests/md_comment_fixture_8c9d8b3_recurring_issues.md <round 1 draft>/md_comment_fixture_8c9d8b3_recurring_issues.md; echo "cmp exit $?"
cmp exit 0
```
The `<!--` count is 1, so the copy has no mid-line `<!--` after L6 (C3); M17 is killed by the `sorted_first` hand fixture, not by the copy.

Synthetic case (C7), measured at the build (scratch script `<scratch>/measure.py`, which imports the test module and repeats the test's steps):
```
removed index 12 (old L13)
end 186 problems [] openers 1 comment lines 6 - 186 count 181
visible/hidden ([], [14, 31, 56, 67, 77, 85, 93, 110, 117, 127, 141, 148, 153, 161, 169, 176, 184])
```
end = 186, problems [], comment L6-L186 (181 lines), 17 of 17 headings hidden: the values 04 round 2 names. No Deviation for C7.

## Connectivity check
- [x] every new function/rule is used: `_lines` (comment_scan, hidden_headings, tests), `comment_scan` (scan_paths and 8 tests), `message` (scan_paths, test_message_format, 8c9d8b3 test), `hidden_headings` (4 tests), `scope_files` (repo, pins, worktree, missing-input tests), `scan_paths` (repo, worktree, unreadable, every-file tests), `load_fixture` (8c9d8b3 and fixture_missing tests); `OPENER`/`HEADING`/`TEMPLATE_HEADING`/`SCOPE_DIRS`/`RI`/`FIXTURE*` each read by a helper or test. The fixture file is read by `test_8c9d8b3_copy_fails_at_line_6`.
- [x] every input has a source, every output has a consumer: inputs are the scoped repo files and the stored fixture (read through `cp._read`); outputs are pytest assertion messages (file:line text from `message`), read by the full suite and the person.
- [x] every branch ends in a defined result: missing RI file -> `missing: logs/recurring-issues.md`; empty glob -> `no files under <dir>`; unreadable -> `<path> unreadable (<reason>)`; fixture missing -> `fixture missing: <path>`; no closer -> UNCLOSED; `<!--` inside a comment -> NESTED; synthetic case with or without a later closer -> its own assert branch (C7 step 4). None skips or passes on absent data.
- [x] no leftover TODOs or unused files: `grep -n "TODO\|FIXME" tests/test_md_comments.py` printed nothing (exit 1); no other file.
- Missing-data grep: `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; `git diff --stat HEAD -- ccbot/` printed nothing, so 0 new or changed hits. The same grep on tests/test_md_comments.py printed nothing (exit 1). No dataclass, no numeric default (`grep -nE ": *(float|int) *= *[0-9]"` exit 1). The `<`/`>` tests in the file compare str.find indices and line numbers (ints, never NaN).
- RI-017 self-check for this file: see `md self-check` in the test output section (05 is in work/, out of the test's scope, 03 step 9).
