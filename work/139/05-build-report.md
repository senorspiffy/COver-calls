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

## Test output (pasted, not summarized)
Full suite, run from the repo root on the build files (02:30 to 02:34 UTC; the files are byte-equal to bbc0325, which was committed from them afterwards with no edit in between). Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-azvebdzj python3 -m pytest -q`, whole output:
```
........................................................................ [  4%]
........................................................................ [  8%]
........................................................................ [ 12%]
............................................................s........... [ 17%]
........................................................................ [ 21%]
........................................................................ [ 25%]
........................................................................ [ 30%]
........................................................................ [ 34%]
...............................................F........................ [ 38%]
........................................................................ [ 43%]
........................................................................ [ 47%]
........................................................................ [ 51%]
........................................................................ [ 56%]
........................................................................ [ 60%]
........................................................................ [ 64%]
........................................................................ [ 69%]
........................................................................ [ 73%]
........................................................................ [ 77%]
........................................................................ [ 82%]
........................................................................ [ 86%]
........................................................................ [ 90%]
........................................................................ [ 95%]
........................................................................ [ 99%]
.........                                                                [100%]
=================================== FAILURES ===================================
___________________ test_repo_pipeline_has_no_skipped_items ____________________

tmp_path = PosixPath('/tmp/pytest-of-root/pytest-717/test_repo_pipeline_has_no_skip0')

    @NO_GIT
    def test_repo_pipeline_has_no_skipped_items(tmp_path):
        """The committed work/ folder: no item may skip a step (RI-007). Runs on a detached worktree of
        HEAD, so another item's uncommitted step files in this tree don't fail it (item 066); run
        check_pipeline.py in the tree for uncommitted files (run-item.md)."""
        flag = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=REPO, capture_output=True,
                              text=True, encoding="utf-8")
        if flag.returncode != 0 or flag.stdout.strip() != "false":
            pytest.skip("REPO is a shallow clone: 083 is judged strictly (item 084); run git fetch --unshallow")
        stash = subprocess.run(["git", "stash", "list"], cwd=REPO, capture_output=True, text=True, encoding="utf-8",
                               errors="replace")         # item 097: the HEAD worktree shares refs/stash
        assert stash.returncode == 0, stash.stderr
        code, out = _run_head(REPO, tmp_path, "check_pipeline.py")
        if stash.stdout.strip():                           # a stash entry: exit 1 by the STASH line alone
            n = len([l for l in stash.stdout.splitlines() if l.strip()])
            assert code == 1, out
            assert _pick(out, "STASH:").startswith(f"STASH: {n} (first: "), out
        else:
>           assert code == 0, out
E           AssertionError: 001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
E             002: complete (FULL)
E             003: complete (FULL)
E             004: LEGACY (07 is combined in work/003/07-audit-task.md)
E             005: LEGACY (07 is combined in work/003/07-audit-task.md)
E             006: LEGACY (07 is combined in work/003/07-audit-task.md)
E             007: LEGACY (07 is combined in work/003/07-audit-task.md)
E             008: LEGACY (07 is combined in work/003/07-audit-task.md)
E             009: complete (FULL)
E             010: complete (FULL)
E             011: complete (FULL)
E             012: complete (FULL)
E             013: complete (FULL)
E             014: complete (FULL)
E             015: complete (FULL)
E             016: complete (FULL)
E             017: complete (FULL)
E             018: complete (FULL)
E             019: complete (FULL)
E             020: complete (FULL)
E             021: complete (FULL)
E             022: complete (FULL)
E             023: complete (RESEARCH ONLY; Waived: 02 (A1, 2026-10-31, item 026: the screen was already delivered; R3's fact check was run afterwards in 026; the person can ask for the R2 language search))
E             024: complete (FULL; Waived: 01 02 03 04 (person, 2026-10-31: approved by merging PR #6, which asked for this waiver by name. Written by A1 in item 026: built and merged before the step check existed; the rule is the person's own decision in 001; I3 ran afterwards in 026. Who-field updated in item 031.))
E             025: complete (FULL)
E             026: complete (FULL)
E             027: complete (FULL)
E             028: complete (FULL)
E             029: complete (FULL)
E             030: complete (FULL)
E             031: complete (FULL)
E             032: complete (FULL)
E             033: complete (FULL)
E             034: complete (FULL)
E             035: complete (FULL)
E             036: complete (FULL)
E             037: complete (FULL)
E             038: complete (FULL)
E             039: complete (FULL)
E             040: complete (FAST)
E             041: complete (FULL)
E             042: complete (FULL)
E             043: complete (FULL)
E             044: complete (FULL)
E             045: complete (FULL)
E             046: complete (FULL)
E             047: complete (FULL)
E             048: complete (FULL)
E             049: complete (FULL)
E             050: complete (FULL)
E             051: complete (FULL)
E             052: complete (FULL)
E             053: complete (FULL)
E             054: complete (FULL)
E             055: complete (FULL)
E             056: complete (FULL)
E             057: complete (RESEARCH ONLY)
E             058: complete (FULL)
E             059: complete (FULL)
E             060: complete (FULL)
E             061: complete (FULL)
E             062: complete (FULL)
E             063: complete (FULL)
E             064: complete (FULL)
E             065: complete (FULL)
E             066: complete (FULL)
E             067: complete (FULL)
E             068: complete (FULL)
E             069: complete (FULL)
E             070: complete (FULL)
E             071: complete (FULL)
E             072: complete (FULL)
E             073: complete (FULL)
E             074: complete (FULL)
E             075: complete (FULL)
E             076: complete (FULL)
E             077: complete (FULL)
E             078: complete (FULL)
E             079: complete (FULL)
E             080: complete (FULL)
E             081: complete (FULL)
E             082: complete (FULL)
E             083: complete (FULL)
E             084: complete (FULL)
E             085: complete (FULL)
E             086: complete (FULL)
E             087: complete (FULL)
E             088: complete (FULL)
E             089: complete (FULL)
E             090: complete (FULL)
E             091: complete (FULL)
E             092: complete (FULL)
E             093: complete (FULL)
E             094: complete (FULL)
E             095: complete (FULL)
E             096: complete (FULL)
E             097: complete (FULL)
E             098: complete (FULL)
E             099: complete (FULL)
E             100: complete (FULL)
E             101: complete (FULL)
E             102: complete (FULL)
E             103: complete (FULL)
E             104: complete (FULL)
E             105: complete (FULL)
E             106: complete (FULL)
E             107: complete (FULL)
E             108: complete (FULL)
E             109: complete (FULL)
E             110: complete (FULL)
E             111: complete (FULL)
E             112: complete (FULL)
E             113: complete (FULL)
E             114: complete (FULL)
E             115: complete (FULL)
E             116: complete (FULL)
E             117: complete (FULL)
E             118: complete (FULL)
E             119: complete (FULL)
E             120: complete (FULL)
E             121: complete (FULL)
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             123: complete (FULL)
E             124: complete (FULL)
E             125: complete (FULL)
E             126: complete (FULL)
E             127: complete (FULL)
E             128: complete (FULL)
E             129: complete (FULL)
E             130: complete (FULL)
E             131: complete (FULL)
E             132: complete (FULL)
E             133: complete (FULL)
E             134: complete (FULL)
E             135: complete (FULL)
E             136: complete (FULL)
E             137: complete (FULL)
E             138: complete (FULL)
E             139: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (2 days)
E               origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (2 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
E             UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0

tests/test_pipeline_check.py:247: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1663 passed, 1 skipped in 237.97s (0:03:57)
```
Suite: 1 failed, 1663 passed, 1 skipped in 237.97s (0:03:57)

The only failing test is `test_repo_pipeline_has_no_skipped_items`, on the pre-existing lines only: `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083`, `UNTRACKED CHANGE: ab4effa`, and 139's own line `139: in progress (FULL: next 05)` (this step in progress). Parent measurement: the same full suite in a scratch worktree of 596a56f (the base when this build started) printed `1 failed, 1614 passed, 1 skipped in 239.35s (0:03:59)`, failing on the same test with the same non-`none` summary lines plus `AWAITING A1: 136`; that one line went away because 2b4de4e (136's A1 PASS, not this item) landed in between. The diff of the two runs' `E` summary lines, item rows excluded, printed only `< AWAITING A1: 136` / `> AWAITING A1: none`. 1663 - 1614 = 49 new ids = the 49 ids of tests/test_md_comments.py (BASE below: 49 ids). Not a defect of this build (item 071 shape).

Test file alone: `python3 -m pytest -q -p no:cacheprovider tests/test_md_comments.py` (same env) printed `49 passed in 0.08s`.

python3.11 compile check (RI-008; `which python3.10` printed nothing, `which exit 1`, so 3.10 is not run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc> python3.11 -X pycache_prefix=<pyc> -m py_compile tests/test_md_comments.py; echo "py_compile exit $?"
py_compile exit 0
```

md self-check (RI-017; this 05 is out of the test's scope): `grep -n '^ \{0,3\}<!-' work/139/05-build-report.md` style checks are replaced by the check_pipeline reader itself: `_md_lines` on this file gives as many rows as raw lines (no text dropped as a comment) and the `Suite:`, `Mutant base:`, `Mutant rows:` and `Scratch dir:` lines are "out" rows (scratch script `<scratch>/gen/mdcheck.py`, output pasted at the end of this section).

Compound checks (04 Guardrail tests). `python3 scripts/conjuncts.py tests/test_md_comments.py <function>` for the six targets, whole output:
```
$ python3 scripts/conjuncts.py tests/test_md_comments.py comment_scan
comment_scan/cmp@+8.1:is fence is not None
comment_scan/call@+9.1:to-match re.fullmatch(rf" {{0,3}}{re.escape(fence[0])}{{{fence[1]},}}[ \t]*", line)
comment_scan/call@+9.1:to-search re.fullmatch(rf" {{0,3}}{re.escape(fence[0])}{{{fence[1]},}}[ \t]*", line)
comment_scan/cmp@+12.1:is-not start is None
comment_scan/call@+13.1:to-match cp.FENCE_OPEN.fullmatch(line)
comment_scan/call@+13.1:to-search cp.FENCE_OPEN.fullmatch(line)
comment_scan/and@+14.1:swap m and not (m[1][0] == "`" and "`" in m[2])
comment_scan/opnd@+14.1:drop m
comment_scan/opnd@+14.2:drop not (m[1][0] == "`" and "`" in m[2])
comment_scan/not@+14.1:drop not (m[1][0] == "`" and "`" in m[2])
comment_scan/and@+14.2:swap m[1][0] == "`" and "`" in m[2]
comment_scan/opnd@+14.3:drop m[1][0] == "`"
comment_scan/cmp@+14.1:ne m[1][0] == "`"
comment_scan/opnd@+14.4:drop "`" in m[2]
comment_scan/cmp@+14.2:not-in "`" in m[2]
comment_scan/call@+17.1:to-fullmatch OPENER.match(line)
comment_scan/call@+17.1:to-search OPENER.match(line)
comment_scan/not@+18.1:drop not m
comment_scan/cmp@+23.1:is start is not None
comment_scan/cmp@+25.1:ne close == -1
comment_scan/cmp@+25.1:le close == -1
comment_scan/cmp@+25.1:ge close == -1
comment_scan/and@+27.1:swap k != -1 and k < end
comment_scan/opnd@+27.1:drop k != -1
comment_scan/cmp@+27.1:eq k != -1
comment_scan/cmp@+27.1:lt k != -1
comment_scan/cmp@+27.1:gt k != -1
comment_scan/opnd@+27.2:drop k < end
comment_scan/cmp@+27.2:le k < end
comment_scan/cmp@+27.2:ge k < end
comment_scan/cmp@+30.1:ne close == -1
comment_scan/cmp@+30.1:le close == -1
comment_scan/cmp@+30.1:ge close == -1
comment_scan/cmp@+35.1:eq k != -1
comment_scan/cmp@+35.1:lt k != -1
comment_scan/cmp@+35.1:gt k != -1
comment_scan/cmp@+37.1:is start is not None
comment_scan/np@+9.1:hand re.fullmatch argument is not a str literal
comment_scan/np@OPENER.1:hand  {0,3}<!-- ({ at 1)
NOT LISTED other-call 21
NOT LISTED subscript 8
NOT LISTED binop 9
NOT LISTED augassign 0
NOT LISTED int-constant 27
CONJUNCTS 39
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py _lines
_lines/call@+2.1:lstrip text.startswith("﻿")
_lines/cmp@+4.1:ne lines[-1] == ""
NOT LISTED other-call 2
NOT LISTED subscript 2
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 2
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py hidden_headings
hidden_headings/call@+2.1:to-fullmatch HEADING.match(line)
hidden_headings/call@+2.1:to-search HEADING.match(line)
hidden_headings/cmp@+3.1:in n not in comment_lines
hidden_headings/cmp@+3.2:not-in n in comment_lines
hidden_headings/np@HEADING.1:hand ## RI-\d{3}: ({ at 8)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 5
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py scope_files
scope_files/test@+4.1:negate ri.is_file()
scope_files/not@+10.1:drop not found
NOT LISTED other-call 6
NOT LISTED subscript 0
NOT LISTED binop 2
NOT LISTED augassign 1
NOT LISTED int-constant 0
CONJUNCTS 2
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py scan_paths
scan_paths/test@+5.1:negate why
NOT LISTED other-call 8
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 2
NOT LISTED int-constant 1
CONJUNCTS 1
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py load_fixture
load_fixture/not@+2.1:drop not path.is_file()
load_fixture/test@+5.1:negate why
NOT LISTED other-call 4
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 2
exit 0
```
Conjunct counts at the build: comment_scan 39, _lines 2, hidden_headings 5, scope_files 2, scan_paths 1, load_fixture 2 (04 round 2's draft counts, unchanged). The --check outputs are at the end of this section.

Bytecode guard for the mutant run (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/pyc-azvebdzj python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/pyc-azvebdzj
```

Mutants. Run at the build commit bbc0325 (code + this 05's build part, item 053/124) with `scripts/mutants.py` from the checkout (`git diff --stat bbc0325 -- scripts/mutants.py` prints nothing). Rows file `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/gen/rows.json` and cell file `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/gen/rows_meta.json`, written by `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/gen/gen_rows.py`, which exits non-zero unless each anchor occurs exactly once in tests/test_md_comments.py. Rows: one per conjunct key (51), the plan ids M1-M18 (18), and 17 NOT LISTED hand rows. Selection: tests/test_md_comments.py only (`--paths`). Command (02:43:30 to 02:47:13 UTC): `(ulimit -v 3000000; PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-azvebdzj python3 scripts/mutants.py --ref bbc0325 --rows <rows.json> --paths tests/test_md_comments.py --scratch <scratch>/mut --timeout 60)`. The `ulimit -v` cap is there because rows c23-c25 make comment_scan append NESTED forever: in an uncapped probe the kernel killed the pytest process for lack of memory (rc -9) in this session's shared memory limit, so the cap keeps that from hitting other processes. The table's Outcome and Failed cells are copied by `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/gen/mktable.py` from the runner lines below (more than 3 ids: the count and the first two, sorted).

Mutant base: 49 ids at bbc03258588e
Mutant rows: 86

| Key or id | Runner id | Mutation | Outcome | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|
| comment_scan/cmp@+8.1:is | c01 | `fence is not None` -> `is None` | KILLED | 42 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/call@+9.1:to-match | c02 | fence closer `re.fullmatch` -> `re.match` | KILLED | test_scan_fixture[fence_closer_with_text] |
| comment_scan/call@+9.1:to-search | c03 | fence closer `re.fullmatch` -> `re.search` | KILLED | test_scan_fixture[fence_closer_with_text] |
| comment_scan/cmp@+12.1:is-not | c04 | `start is None` -> `is not None` (L85) | KILLED | 20 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/call@+13.1:to-match | c05 | `FENCE_OPEN.fullmatch` -> `.match` | SURVIVED | none |
| comment_scan/call@+13.1:to-search | c06 | `FENCE_OPEN.fullmatch` -> `.search` | KILLED | test_scan_fixture[fence_midline_not_opener] |
| comment_scan/and@+14.1:swap | c07 | `m and not (...)` -> `m or not (...)` | KILLED | 38 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/opnd@+14.1:drop | c08 | drop `m and` | KILLED | 38 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/opnd@+14.2:drop | c09 | drop `and not (...)`: `if m:` | KILLED | test_scan_fixture[backtick_info_backtick] |
| comment_scan/not@+14.1:drop | c10 | drop `not` | KILLED | 7 ids, first test_scan_fixture[backtick_fence], test_scan_fixture[backtick_info_backtick] |
| comment_scan/and@+14.2:swap | c11 | inner `and` -> `or` | KILLED | 5 ids, first test_scan_fixture[backtick_fence], test_scan_fixture[fence_closer_with_text] |
| comment_scan/opnd@+14.3:drop | c12 | drop `m[1][0] == "`"` | KILLED | test_scan_fixture[tilde_info_backtick] |
| comment_scan/cmp@+14.1:ne | c13 | `m[1][0] == "`"` -> `!=` | KILLED | test_scan_fixture[backtick_info_backtick], test_scan_fixture[tilde_info_backtick] |
| comment_scan/opnd@+14.4:drop | c14 | drop `"`" in m[2]` | KILLED | 4 ids, first test_scan_fixture[backtick_fence], test_scan_fixture[fence_closer_with_text] |
| comment_scan/cmp@+14.2:not-in | c15 | `"`" in m[2]` -> `not in` | KILLED | 5 ids, first test_scan_fixture[backtick_fence], test_scan_fixture[backtick_info_backtick] |
| comment_scan/call@+17.1:to-fullmatch | c16 | `OPENER.match` -> `.fullmatch` | KILLED | 18 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/call@+17.1:to-search | c17 | `OPENER.match` -> `.search` (M5) | KILLED | 7 ids, first test_scan_fixture[code_span_mid], test_scan_fixture[code_span_start] |
| comment_scan/not@+18.1:drop | c18 | `if not m:` -> `if m:` | KILLED | 34 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/cmp@+23.1:is | c19 | `while start is not None` -> `is None` | KILLED | 14 ids, first test_closer_dropped_from_head_copy_hides_headings, test_heading_after_code_span_closer |
| comment_scan/cmp@+25.1:ne | c20 | `end = ... if close == -1` -> `!=` | KILLED | 4 ids, first test_scan_fixture[nested_line], test_scan_fixture[reopen_closed] |
| comment_scan/cmp@+25.1:le | c21 | `close == -1` -> `<=` (L98) | SURVIVED | none |
| comment_scan/cmp@+25.1:ge | c22 | `close == -1` -> `>=` (L98) | KILLED | test_scan_fixture[reopen_closed], test_scan_fixture[reopen_unclosed] |
| comment_scan/and@+27.1:swap | c23 | `k != -1 and k < end` -> `or` | ERROR (no junit result) | n/a (row did not finish) |
| comment_scan/opnd@+27.1:drop | c24 | drop `k != -1` | ERROR (no junit result) | n/a (row did not finish) |
| comment_scan/cmp@+27.1:eq | c25 | `k != -1` -> `==` (L100) | ERROR (no junit result) | n/a (row did not finish) |
| comment_scan/cmp@+27.1:lt | c26 | `k != -1` -> `<` (L100) | KILLED | test_scan_fixture[nested_inline], test_scan_fixture[nested_line], test_scan_fixture[sorted_first] |
| comment_scan/cmp@+27.1:gt | c27 | `k != -1` -> `>` (L100) | SURVIVED | none |
| comment_scan/opnd@+27.2:drop | c28 | drop `k < end` | KILLED | test_scan_fixture[reopen_closed], test_scan_fixture[reopen_unclosed] |
| comment_scan/cmp@+27.2:le | c29 | `k < end` -> `<=` | SURVIVED | none |
| comment_scan/cmp@+27.2:ge | c30 | `k < end` -> `>=` | KILLED | 5 ids, first test_scan_fixture[nested_inline], test_scan_fixture[nested_line] |
| comment_scan/cmp@+30.1:ne | c31 | `if close == -1: break` -> `!=` | ERROR (timeout 60 s) | n/a (row did not finish) |
| comment_scan/cmp@+30.1:le | c32 | `if close == -1: break` -> `<=` | SURVIVED | none |
| comment_scan/cmp@+30.1:ge | c33 | `if close == -1: break` -> `>=` | KILLED | 13 ids, first test_closer_dropped_from_head_copy_hides_headings, test_heading_after_code_span_closer |
| comment_scan/cmp@+35.1:eq | c34 | reopen `k != -1` -> `==` | ERROR (timeout 60 s) | n/a (row did not finish) |
| comment_scan/cmp@+35.1:lt | c35 | reopen `k != -1` -> `<` | KILLED | test_scan_fixture[reopen_unclosed] |
| comment_scan/cmp@+35.1:gt | c36 | reopen `k != -1` -> `>` | SURVIVED | none |
| comment_scan/cmp@+37.1:is | c37 | EOF `start is not None` -> `is None` (M1 shape) | KILLED | 42 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| comment_scan/np@+9.1:hand | c38 | fence closer drops `{re.escape(fence[0])}` length pin: `{{{fence[1]},}}` -> `{{1,}}` | KILLED | test_scan_fixture[short_closer_in_long_fence] |
| comment_scan/np@OPENER.1:hand | c39 | OPENER ` {0,3}&lt;!--` -> `\s*&lt;!--` (M4) | KILLED | test_scan_fixture[four_space], test_scan_fixture[tab] |
| _lines/call@+2.1:lstrip | l01 | `text.startswith(BOM)` -> `text.lstrip().startswith(BOM)` | KILLED | test_scan_fixture[lf_then_bom] |
| _lines/cmp@+4.1:ne | l02 | `lines[-1] == ""` -> `!=` | KILLED | 14 ids, first test_8c9d8b3_copy_fails_at_line_6, test_scan_fixture[backtick_info_backtick] |
| hidden_headings/call@+2.1:to-fullmatch | h01 | `HEADING.match` -> `.fullmatch` | KILLED | 5 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| hidden_headings/call@+2.1:to-search | h02 | `HEADING.match` -> `.search` | KILLED | test_hidden_heading_fixture |
| hidden_headings/cmp@+3.1:in | h03 | visible `not in` -> `in` | KILLED | test_heading_after_code_span_closer, test_hidden_heading_fixture, test_ri_headings_visible |
| hidden_headings/cmp@+3.2:not-in | h04 | hidden `in` -> `not in` | KILLED | 5 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| hidden_headings/np@HEADING.1:hand | h05 | HEADING `## RI-\d{3}:` -> `## RI-` (M7) | KILLED | test_ri_headings_visible |
| scope_files/test@+4.1:negate | s01 | `if ri.is_file()` -> `if not ri.is_file()` | KILLED | 5 ids, first test_missing_inputs[empty_dir], test_missing_inputs[no_ri_file] |
| scope_files/not@+10.1:drop | s02 | `if not found` -> `if found` | KILLED | 5 ids, first test_missing_inputs[empty_dir], test_missing_inputs[no_ri_file] |
| scan_paths/test@+5.1:negate | p01 | `if why:` -> `if not why:` (scan_paths) | KILLED | 4 ids, first test_missing_inputs[unreadable], test_repo_markdown_comments_closed |
| load_fixture/not@+2.1:drop | f01 | `if not path.is_file()` -> `if path.is_file()` | KILLED | test_8c9d8b3_copy_fails_at_line_6, test_missing_inputs[fixture_missing] |
| load_fixture/test@+5.1:negate | f02 | `if why:` -> `if not why:` (load_fixture) | KILLED | test_8c9d8b3_copy_fails_at_line_6 |
| M1 | M1 | UNCLOSED never reported: drop the EOF append | KILLED | 14 ids, first test_8c9d8b3_copy_fails_at_line_6, test_scan_fixture[backtick_info_backtick] |
| M2 | M2 | no fence tracking: FENCE_OPEN never opens | KILLED | 6 ids, first test_scan_fixture[backtick_fence], test_scan_fixture[fence_closer_with_text] |
| M3 | M3 | closer searched from p+4: `m.end() - 2` -> `m.end()` | KILLED | test_scan_fixture[short_dash_gt], test_scan_fixture[short_gt] |
| M4 | M4 | indent `\s*` (same edit as c39) | KILLED | test_scan_fixture[four_space], test_scan_fixture[tab] |
| M5 | M5 | `OPENER.search` (same edit as c17) | KILLED | 7 ids, first test_scan_fixture[code_span_mid], test_scan_fixture[code_span_start] |
| M6 | M6 | no NESTED check: drop the NESTED append | KILLED | test_scan_fixture[nested_inline], test_scan_fixture[nested_line], test_scan_fixture[sorted_first] |
| M7 | M7 | heading `## RI-` (same edit as h05) | KILLED | test_ri_headings_visible |
| M8 | M8 | fences tracked inside a comment: fence check before the comment state | KILLED | test_scan_fixture[fence_in_comment] |
| M9 | M9 | closer line rest not rescanned: `k = line.find("&lt;!--", close + 3)` -> `k = -1` | KILLED | test_scan_fixture[reopen_unclosed] |
| M10 | M10 | `splitlines()` | KILLED | test_scan_fixture[lf_only_formfeed] |
| M11 | M11 | hidden_headings always visible | KILLED | test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings, test_hidden_heading_fixture |
| M12 | M12 | OPENER never matches | KILLED | 20 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| M13 | M13 | no BOM strip | KILLED | test_scan_fixture[bom_unclosed] |
| M14 | M14 | scope_files uses rglob | KILLED | test_missing_inputs[empty_dir], test_scope_ignores_worktrees |
| M15 | M15 | unreadable skipped silently | KILLED | test_missing_inputs[unreadable] |
| M16 | M16 | empty glob not reported | KILLED | test_missing_inputs[empty_dir] |
| M17 | M17 | problems not sorted | KILLED | test_scan_fixture[sorted_first] |
| M18 | M18 | backticked `--&gt;` not a closer: skip a `--&gt;` with an odd number of backticks before it on its line | KILLED | test_closer_dropped_from_head_copy_hides_headings, test_heading_after_code_span_closer, test_scan_fixture[closer_in_code_span] |
| nb1 | nb1 | comment_scan NOT LISTED binop: `openers + 1` -> `openers` (opener line) | KILLED | test_repo_markdown_comments_closed, test_scan_paths_reports_every_file |
| nb2 | nb2 | comment_scan NOT LISTED binop: `range(start, n + 1)` -> `range(start, n)` (closed comment) | KILLED | test_closer_dropped_from_head_copy_hides_headings |
| nb3 | nb3 | comment_scan NOT LISTED binop: UNCLOSED end `len(lines)` -> `len(lines) - 1` | KILLED | 14 ids, first test_8c9d8b3_copy_fails_at_line_6, test_scan_fixture[backtick_info_backtick] |
| nb4 | nb4 | comment_scan NOT LISTED binop: `range(start, len(lines) + 1)` -> `len(lines)` (unclosed) | KILLED | test_hidden_heading_fixture |
| ns1 | ns1 | comment_scan NOT LISTED subscript: fence key `(m[1][0], len(m[1]))` -> `("`", len(m[1]))` | KILLED | test_scan_fixture[tilde_fence_then_opener] |
| ni1 | ni1 | comment_scan NOT LISTED int-constant: `enumerate(lines, 1)` -> `0` | KILLED | 17 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| no1 | no1 | comment_scan NOT LISTED other-call: NESTED scan from `nest` -> from `pos` | SURVIVED | none |
| ls1 | ls1 | _lines NOT LISTED subscript: `text[1:]` -> `text[2:]` | KILLED | test_scan_fixture[bom_unclosed] |
| ls2 | ls2 | _lines NOT LISTED subscript: `lines[-1]` -> `lines[0]` | KILLED | 13 ids, first test_8c9d8b3_copy_fails_at_line_6, test_scan_fixture[backtick_info_backtick] |
| lo1 | lo1 | _lines NOT LISTED other-call: `lines.pop()` -> `lines.pop(0)` | KILLED | 23 ids, first test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings |
| hi1 | hi1 | hidden_headings NOT LISTED int-constant: `enumerate(_lines(text), 1)` -> `0` | KILLED | test_heading_after_code_span_closer, test_hidden_heading_fixture |
| sa1 | sa1 | scope_files NOT LISTED augassign: `files += found` -> `files = found` | KILLED | 4 ids, first test_claude_md_dirs_in_scope, test_repo_markdown_comments_closed |
| sb1 | sb1 | scope_files NOT LISTED binop: `root / d` -> `REPO / d` | KILLED | test_missing_inputs[empty_dir], test_scope_ignores_worktrees |
| pa1 | pa1 | scan_paths NOT LISTED augassign: `openers += n` -> `openers = n` | KILLED | test_repo_markdown_comments_closed, test_scan_paths_reports_every_file |
| pa2 | pa2 | scan_paths NOT LISTED augassign: `messages += [...]` -> `messages = [...]` | KILLED | test_scan_paths_reports_every_file |
| po1 | po1 | scan_paths NOT LISTED other-call: `comment_scan(text)` -> `comment_scan("")` | KILLED | test_repo_markdown_comments_closed, test_scan_paths_reports_every_file |
| fo1 | fo1 | load_fixture NOT LISTED other-call: `return text, None` -> `return "", None` | KILLED | test_8c9d8b3_copy_fails_at_line_6 |

Runner output, whole:
```
REF bbc0325 = bbc03258588edb93d0594880f5b16ce6a5c882ef
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == bbc03258588e:pyproject.toml
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == bbc03258588e:tests/conftest.py
FILE tests/test_md_comments.py sha256 d96ff63fce5e42183d7c0ad47fdb6184dd625c091f3b5230c1c5eb2eb15f3148 == bbc03258588e:tests/test_md_comments.py
CLEAN 0 lines
SELECT tests/test_md_comments.py
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-base-3pntie62
BASE exit 0 | 49 ids | bbc03258588e | 49 passed, 0 skipped
c01 KILLED | 42 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-0-_a9a8q7y
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[stray_closer]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c02 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-1-kpuw9799
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c03 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-2-x8oej_b8
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c04 KILLED | 20 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-3-ghm_kvk7
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c05 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-4-_yq30gzj
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c06 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-5-nwg1mztw
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c07 KILLED | 38 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-6-fm7x_2z8
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[stray_closer]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c08 KILLED | 38 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-7-wes5jgis
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[stray_closer]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c09 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-8-y0qqiabd
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c10 KILLED | 7 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-9-4t_2a15t
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c11 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-10-rcnh1z7i
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c12 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-11-lx3jcfg5
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c13 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-12-qt6w9u0x
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c14 KILLED | 4 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-13-vjzsb19i
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c15 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-14-33cnjibm
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c16 KILLED | 18 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-15-wsxk7z2k
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c17 KILLED | 7 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-16-ovgc8d9z
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c18 KILLED | 34 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-17-34945b3p
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[stray_closer]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c19 KILLED | 14 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-18-p721owx5
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c20 KILLED | 4 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-19-sg3b6o_k
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c21 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-20-sxu25lsr
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c22 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-21-53n5tjcy
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c23 ERROR (no junit result) | counts n/a | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-22-4f4a_jnc
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c24 ERROR (no junit result) | counts n/a | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-23-ippo6e3w
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c25 ERROR (no junit result) | counts n/a | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-24-nnckpbdj
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c26 KILLED | 3 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-25-7wguh_yx
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c27 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-26-7vqjpth5
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c28 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-27-r_3lgnk0
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c29 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-28-d1se1t6b
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c30 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-29-d5nmeup1
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c31 ERROR (timeout 60 s) | counts n/a | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-30-rpeqbovs
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c32 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-31-ljqmt84k
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c33 KILLED | 13 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-32-586h537_
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c34 ERROR (timeout 60 s) | counts n/a | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-33-qaqlp6jd
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c35 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-34-bx9191bn
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c36 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-35-puo0nzsl
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c37 KILLED | 42 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-36-rv93v7cl
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[daily_audit_shape]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_closed]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[stray_closer]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c38 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-37-eebyevbl
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
c39 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-38-cumpbp6f
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
l01 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-39-n5avcgqr
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
l02 KILLED | 14 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-40-7nget36i
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
h01 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-41-erq93528
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_ri_headings_visible
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
h02 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-42-enit85au
    FAILED tests.test_md_comments::test_hidden_heading_fixture
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
h03 KILLED | 3 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-43-egxsg89j
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_ri_headings_visible
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
h04 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-44-f762e2r2
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_ri_headings_visible
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
h05 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-45-cxf74cpe
    FAILED tests.test_md_comments::test_ri_headings_visible
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
s01 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-46-07y5gnxj
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[no_ri_file]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
s02 KILLED | 5 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-47-7fx1313x
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[no_ri_file]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
p01 KILLED | 4 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-48-jf61ju23
    FAILED tests.test_md_comments::test_missing_inputs[unreadable]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
f01 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-49-4m7y7s4o
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_missing_inputs[fixture_missing]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
f02 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-50-xygwl27r
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M1 KILLED | 14 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-51-9iozyk7u
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M2 KILLED | 6 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-52-a5tbjqzu
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[fence_closer_with_text]
    FAILED tests.test_md_comments::test_scan_fixture[short_closer_in_long_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M3 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-53-xdq3e98m
    FAILED tests.test_md_comments::test_scan_fixture[short_dash_gt]
    FAILED tests.test_md_comments::test_scan_fixture[short_gt]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M4 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-54-vcnc94fh
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M5 KILLED | 7 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-55-ig426lqb
    FAILED tests.test_md_comments::test_scan_fixture[code_span_mid]
    FAILED tests.test_md_comments::test_scan_fixture[code_span_start]
    FAILED tests.test_md_comments::test_scan_fixture[four_space]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_list]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_midline]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_quote]
    FAILED tests.test_md_comments::test_scan_fixture[tab]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M6 KILLED | 3 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-56-dwxdkhi_
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M7 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-57-nkyjlf4y
    FAILED tests.test_md_comments::test_ri_headings_visible
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M8 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-58-t436aq85
    FAILED tests.test_md_comments::test_scan_fixture[fence_in_comment]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M9 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-59-mwjk_j3o
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M10 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-60-2grnxvx0
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M11 KILLED | 3 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-61-nywvci7g
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_hidden_heading_fixture
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M12 KILLED | 20 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-62-i1iti7ph
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_ri_headings_visible
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M13 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-63-md374iti
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M14 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-64-o5njp93d
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M15 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-65-aigan5kn
    FAILED tests.test_md_comments::test_missing_inputs[unreadable]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M16 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-66-gfw7djg1
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M17 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-67-jk001k0x
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
M18 KILLED | 3 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-68-utsb5m4h
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_scan_fixture[closer_in_code_span]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
nb1 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-69-ccv3ngt4
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
nb2 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-70-h2fxb0cb
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
nb3 KILLED | 14 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-71-52ofd3gv
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
nb4 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-72-ruzof4ar
    FAILED tests.test_md_comments::test_hidden_heading_fixture
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
ns1 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-73-v6k3faqt
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
ni1 KILLED | 17 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-74-9qbyp7sv
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
no1 SURVIVED | 0 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-75-k7fufw20
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
ls1 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-76-ng9anvlj
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
ls2 KILLED | 13 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-77-rrqu94lt
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
lo1 KILLED | 23 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-78-t1xyhbis
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
    FAILED tests.test_md_comments::test_closer_dropped_from_head_copy_hides_headings
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
    FAILED tests.test_md_comments::test_scan_fixture[backtick_fence]
    FAILED tests.test_md_comments::test_scan_fixture[backtick_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[bom_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[fence_midline_not_opener]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_after_multiline]
    FAILED tests.test_md_comments::test_scan_fixture[lf_only_formfeed]
    FAILED tests.test_md_comments::test_scan_fixture[lf_then_bom]
    FAILED tests.test_md_comments::test_scan_fixture[nested_inline]
    FAILED tests.test_md_comments::test_scan_fixture[nested_line]
    FAILED tests.test_md_comments::test_scan_fixture[not_checked_after_div]
    FAILED tests.test_md_comments::test_scan_fixture[reopen_unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[sorted_first]
    FAILED tests.test_md_comments::test_scan_fixture[three_space]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_fence_then_opener]
    FAILED tests.test_md_comments::test_scan_fixture[tilde_info_backtick]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed]
    FAILED tests.test_md_comments::test_scan_fixture[unclosed_fence]
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
hi1 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-79-j6rdhug7
    FAILED tests.test_md_comments::test_heading_after_code_span_closer
    FAILED tests.test_md_comments::test_hidden_heading_fixture
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
sa1 KILLED | 4 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-80-6133fcj0
    FAILED tests.test_md_comments::test_claude_md_dirs_in_scope
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
sb1 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-81-6s6k38yv
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
pa1 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-82-v7qbikl7
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
pa2 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-83-gly31_ix
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
po1 KILLED | 2 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-84-fpl2_37x
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scan_paths_reports_every_file
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
fo1 KILLED | 1 failed of 49 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/tmpb_p3z1no/pyc-85-t9c2xeve
    FAILED tests.test_md_comments::test_8c9d8b3_copy_fails_at_line_6
RESTORED tests/test_md_comments.py sha256 d96ff63fce5e
ROWS 86
mutants exit 1
```

Outcome summary from the runner lines: 74 KILLED, 7 SURVIVED, 5 ERROR; runner exit 1 (any ERROR row gives 1; exit 2 would void the run). Every plan id M1-M18 is KILLED, each by the test 04 names or a test in the same list (their failed ids are in the Failed cells; the full lists are in the runner output).

The 5 ERROR rows are mutants that never finish, so no test can pass under them, but the runner does not count them as kills: c23 (`or`), c24 (drop `k != -1`) and c25 (`k == -1`) loop forever on the NESTED scan, appending a problem each turn (each hit the 3 GB cap and pytest died without a junit file; a probe of each with `-x` showed `MemoryError` in test_repo_markdown_comments_closed; in the first run below c25 ran out the 60 s timeout instead); c31 (`if close != -1: break`) closes the comment on a line with no closer and then re-finds the same `<!--` from index 2 (for example the 3-space fixture), forever; c34 (reopen when `k == -1`) re-finds the same closer from index 1, forever. Those keys are covered by their rows; their outcome is ERROR, stated here, not counted as KILLED.

The 7 SURVIVED rows are equivalent mutants:
equivalent: comment_scan/call@+13.1:to-match FENCE_OPEN is ` {0,3}(`{3,}|~{3,})(.*)`, ending in `(.*)`, and a line from `_lines` holds no LF, so `.match` always reaches the end of the line: `.match` and `.fullmatch` agree on every line.
equivalent: comment_scan/cmp@+25.1:le `close` is a `str.find` result, so it is never below -1: `close <= -1` is `close == -1`.
equivalent: comment_scan/cmp@+27.1:gt `k` is a `str.find` result (>= -1): `k > -1` is `k != -1`.
equivalent: comment_scan/cmp@+27.2:le `k == end` cannot happen: when `end` is the closer index, `line[end]` is `-` but `line[k]` is `<`; when `end` is `len(line)`, `find` never returns `len(line)` for a 4-character needle.
equivalent: comment_scan/cmp@+30.1:le same as cmp@+25.1:le (`close >= -1`).
equivalent: comment_scan/cmp@+35.1:gt same as cmp@+27.1:gt (`k >= -1`).
Hand row no1 (NESTED scan from `pos` instead of `nest`, not a key): `pos` is `nest - 2`, and the two characters at `pos` and `pos + 1` are `--` of the opener just found, so no `<!-` + `-` can start there; the first hit from `pos` and from `nest` is the same.

NOT LISTED kinds with n > 0 (items 114, 125):
- comment_scan: other-call 21 -> plan rows M1 and M6 (`problems.append`), M3 (`m.end()`), M9 and no1 (`line.find` of the opener), M17 (`sorted`), M18 (`line.find` of the closer), M10 (through `_lines`); the other calls (`enumerate`, `len`, `comment_lines.update`, `range`, `re.escape`, `cp.FENCE_OPEN.fullmatch` is keyed) are plumbing whose change crashes every scan test or is covered by the binop rows: none: not a decision point. subscript 8 -> ns1 (`m[1][0]` in the fence key) and the keyed rows c12-c15 (`m[1][0]`, `m[2]`); `fence[0]`, `fence[1]` -> c38 (the length pin) and ns1; none other. binop 9 -> nb1-nb4 and M3 (`m.end() - 2`); `close + 3` -> `close` is equivalent (the closer's 3 characters hold no `<`), `k + 4` in the inner loop and `k + 2`/`k + 4` on reopen: none: not separately rowed (c26/c28/c35 and reopen_* fixtures pin the reopen path). int-constant 27 -> ni1 (`enumerate(lines, 1)`); the `-1` and offset constants are mutated through the cmp rows c20-c36 and binop rows; none other.
- _lines: other-call 2 -> M10 (`split`), lo1 (`pop`). subscript 2 -> ls1 (`text[1:]`), ls2 (`lines[-1]`). int-constant 2 -> ls1 (1 to 2), ls2 (-1 to 0).
- hidden_headings: other-call 2 -> hi1 (`enumerate(..., 1)`); `_lines(text)` is covered by the _lines rows. int-constant 1 -> hi1.
- scope_files: other-call 6 -> M14 (`glob` to `rglob`), sb1, M16 (`problems.append` of the empty glob); `ri.is_file()` is keyed (s01); `sorted`, `files.append`: none: not a decision point. binop 2 -> sb1 (`root / d`); `root / RI`: none, its change is the no_ri_file case, pinned by test_missing_inputs[no_ri_file]. augassign 1 -> sa1.
- scan_paths: other-call 8 -> M15 (`messages.append`), po1 (`comment_scan(text)`); `cp._read`, `cp._UNREAD.get`, `cp._shown`, `message`, `relative_to`, `as_posix`: none: message text pinned by test_scan_paths_reports_every_file and test_missing_inputs[unreadable]. augassign 2 -> pa1, pa2. int-constant 1 (`openers = 0`): none, and a known limit: a start of 1 would pass, because 04 pins `openers >= 11` as a floor, not an equality.
- load_fixture: other-call 4 -> fo1 (`return text`); `path.is_file()` and `cp._read` keyed (f01, f02); the reason text pinned by test_missing_inputs[fixture_missing]. 
- binop 0, augassign 0 where printed: none, n is 0.

Coverage check, `python3 scripts/conjuncts.py tests/test_md_comments.py <function> --check work/139/05-build-report.md` for each target, run on this file as committed with this section:
```
$ python3 scripts/conjuncts.py tests/test_md_comments.py comment_scan --check work/139/05-build-report.md; echo "exit $?"
comment_scan/cmp@+8.1:is fence is not None
comment_scan/call@+9.1:to-match re.fullmatch(rf" {{0,3}}{re.escape(fence[0])}{{{fence[1]},}}[ \t]*", line)
comment_scan/call@+9.1:to-search re.fullmatch(rf" {{0,3}}{re.escape(fence[0])}{{{fence[1]},}}[ \t]*", line)
comment_scan/cmp@+12.1:is-not start is None
comment_scan/call@+13.1:to-match cp.FENCE_OPEN.fullmatch(line)
comment_scan/call@+13.1:to-search cp.FENCE_OPEN.fullmatch(line)
comment_scan/and@+14.1:swap m and not (m[1][0] == "`" and "`" in m[2])
comment_scan/opnd@+14.1:drop m
comment_scan/opnd@+14.2:drop not (m[1][0] == "`" and "`" in m[2])
comment_scan/not@+14.1:drop not (m[1][0] == "`" and "`" in m[2])
comment_scan/and@+14.2:swap m[1][0] == "`" and "`" in m[2]
comment_scan/opnd@+14.3:drop m[1][0] == "`"
comment_scan/cmp@+14.1:ne m[1][0] == "`"
comment_scan/opnd@+14.4:drop "`" in m[2]
comment_scan/cmp@+14.2:not-in "`" in m[2]
comment_scan/call@+17.1:to-fullmatch OPENER.match(line)
comment_scan/call@+17.1:to-search OPENER.match(line)
comment_scan/not@+18.1:drop not m
comment_scan/cmp@+23.1:is start is not None
comment_scan/cmp@+25.1:ne close == -1
comment_scan/cmp@+25.1:le close == -1
comment_scan/cmp@+25.1:ge close == -1
comment_scan/and@+27.1:swap k != -1 and k < end
comment_scan/opnd@+27.1:drop k != -1
comment_scan/cmp@+27.1:eq k != -1
comment_scan/cmp@+27.1:lt k != -1
comment_scan/cmp@+27.1:gt k != -1
comment_scan/opnd@+27.2:drop k < end
comment_scan/cmp@+27.2:le k < end
comment_scan/cmp@+27.2:ge k < end
comment_scan/cmp@+30.1:ne close == -1
comment_scan/cmp@+30.1:le close == -1
comment_scan/cmp@+30.1:ge close == -1
comment_scan/cmp@+35.1:eq k != -1
comment_scan/cmp@+35.1:lt k != -1
comment_scan/cmp@+35.1:gt k != -1
comment_scan/cmp@+37.1:is start is not None
comment_scan/np@+9.1:hand re.fullmatch argument is not a str literal
comment_scan/np@OPENER.1:hand  {0,3}<!-- ({ at 1)
NOT LISTED other-call 21
NOT LISTED subscript 8
NOT LISTED binop 9
NOT LISTED augassign 0
NOT LISTED int-constant 27
CONJUNCTS 39
CHECK 39 of 39 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py _lines --check work/139/05-build-report.md; echo "exit $?"
_lines/call@+2.1:lstrip text.startswith("﻿")
_lines/cmp@+4.1:ne lines[-1] == ""
NOT LISTED other-call 2
NOT LISTED subscript 2
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 2
CONJUNCTS 2
CHECK 2 of 2 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py hidden_headings --check work/139/05-build-report.md; echo "exit $?"
hidden_headings/call@+2.1:to-fullmatch HEADING.match(line)
hidden_headings/call@+2.1:to-search HEADING.match(line)
hidden_headings/cmp@+3.1:in n not in comment_lines
hidden_headings/cmp@+3.2:not-in n in comment_lines
hidden_headings/np@HEADING.1:hand ## RI-\d{3}: ({ at 8)
NOT LISTED other-call 2
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 1
CONJUNCTS 5
CHECK 5 of 5 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py scope_files --check work/139/05-build-report.md; echo "exit $?"
scope_files/test@+4.1:negate ri.is_file()
scope_files/not@+10.1:drop not found
NOT LISTED other-call 6
NOT LISTED subscript 0
NOT LISTED binop 2
NOT LISTED augassign 1
NOT LISTED int-constant 0
CONJUNCTS 2
CHECK 2 of 2 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py scan_paths --check work/139/05-build-report.md; echo "exit $?"
scan_paths/test@+5.1:negate why
NOT LISTED other-call 8
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 2
NOT LISTED int-constant 1
CONJUNCTS 1
CHECK 1 of 1 listed covered, 0 missing, 0 unknown
exit 0
$ python3 scripts/conjuncts.py tests/test_md_comments.py load_fixture --check work/139/05-build-report.md; echo "exit $?"
load_fixture/not@+2.1:drop not path.is_file()
load_fixture/test@+5.1:negate why
NOT LISTED other-call 4
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 2
CHECK 2 of 2 listed covered, 0 missing, 0 unknown
exit 0
```

md self-check output:
```
raw lines 1396 md rows 1396 unclosed fence False
suite ['1 failed, 1663 passed, 1 skipped in 237.97s (0:03:57)']
OUT Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v2
OUT Suite: 1 failed, 1663 passed, 1 skipped in 237.97s (0:03:57)
OUT Mutant base: 49 ids at bbc03258588e
OUT Mutant rows: 86
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 2b4de4e bbc0325` lists only tests/md_comment_fixture_8c9d8b3_recurring_issues.md, tests/test_md_comments.py and work/139/05-build-report.md; no ccbot/, config/ or data/ file).

## Files changed (count from the command, item 012/118/123/128)
Run at 02:33 UTC, before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
?? tests/md_comment_fixture_8c9d8b3_recurring_issues.md
?? tests/test_md_comments.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
Both listed paths were made by this round. After bbc0325 the same listing is empty (they are committed).

## Deviations from plan
1. Round 1 stop (recorded as asked): round 1 I2 stopped before building because 04 round 1 (and 03 step 5) expected `test_closer_dropped_from_head_copy_fails_at_line_6` to give `(6, "UNCLOSED", _)`, which nobody had computed and which is false at head (the backticked closer in RI-017 ends the comment at new L186). Round 1 made no file and no commit. I1's round 2 (C7-C11) fixes it; this build follows round 2, and the measured values match it (end 186, problems [], L6-L186, 17 of 17 hidden).
2. Extra fixtures and one extra test id, added so that each conjunct key row has a fixture it fails (04 Guardrail tests: "one mutant row per printed key ..., each with the fixture it fails"). A probe in a scratch worktree (not evidence) showed 10 non-equivalent survivors with only 04's fixtures. I added, all in tests/test_md_comments.py: `test_scan_fixture` ids `fence_closer_with_text` (c02, c03), `fence_midline_not_opener` (c06), `backtick_info_backtick` (c09, c13), `tilde_info_backtick` (c12), `short_closer_in_long_fence` (c38), `tilde_fence_then_opener` (ns1), `lf_then_bom` (l01); a second assert in `test_hidden_heading_fixture` (`"x ## RI-001: y\n"` gives no heading; h02); and `test_scan_paths_reports_every_file` (pa2). Each expected value is the scanner's current output, which follows 03's rules (fence rules (i), BOM only at offset 0, line-start headings). I3 should judge whether these extra ids are within the plan. No helper was changed for them.
3. `sorted_first` is the name I gave the M17 hand fixture 04 asks for; it asserts the whole list `[(1, "UNCLOSED", 2), (2, "NESTED", 2)]`, which includes 04's `problems[0] == (1, UNCLOSED, 2)`.
4. 5 conjunct rows end ERROR (non-terminating mutants, explained above), not KILLED; 04 asks only that the M ids be KILLED and the keys be covered, which hold.
5. M18's form. 04 C10 defines M18 as a closer "not counted when it is inside backticks, for example by skipping a `--` + `>` that has a backtick just before it", killed by closer_in_code_span and the synthetic test. A first full run at bbc0325 (02:35 to 02:39 UTC, same rows except M18; output kept at `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-139-r2-v20kk3nt/mut/out_run1.txt`, not evidence here) used that example and printed `M18 KILLED | 2 failed of 49 ids` (test_heading_after_code_span_closer, test_scan_fixture[closer_in_code_span]): the synthetic test passed, because head L191's closer follows a quote (`'`), not a backtick, so the comment still closed. The run pasted above uses the "inside backticks" form itself (an odd number of backticks before the closer on its line), which also skips L191's closer; it is KILLED by all three ids, as 04 says. All other rows are unchanged between the runs; run 1's outcomes were the same except c25 (timeout there, no junit here).
6. Base moved from 596a56f to 2b4de4e during the build (136's A1 commit, 2 files, none in this item's scope).

For A1 (no RI edit on this branch, item 036):
- RI-017 wording (C1): the proposed guardrail says `.claude/**/*.md`; 139 checks `.claude/agents/*.md` and `.claude/commands/*.md` only (worktrees live under `.claude/worktrees/`), and `test_claude_md_dirs_in_scope` fails when a new `.claude/<dir>/*.md` appears.
- RI-017 limit (C11): RI-017's own text holds three literal closers (head L187, L188, L191), so a dropped closer at head is caught by the heading check (17 of 17 hidden), not by UNCLOSED. The 8c9d8b3 copy still fails at L6 (`logs/recurring-issues.md@8c9d8b3:6 <!-` + `- never closed; hides L6-L175`) and M1 is KILLED, so the GUARDED condition can be met once 139 is merged.
- Follow-up (03 step 9): work/*/*.md and logs/audit/*.md are out of scope; check_pipeline `_md_lines` drops comments before it tracks fences (item 077 gap, check_pipeline L357-360). This 05 had to keep every opener after its last closer for that reason (md self-check above).

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

Recurring issues checked (logs/recurring-issues.md read first; each open or ESCALATED entry checked against this build):
RI-001: held. Every count 04 names was measured at the build and pasted: fixture gate (sha, 175 lines, 0 closers, 1 opener at L6), synthetic case (end 186, 0 problems, 17 hidden), BASE 49 ids, conjunct counts; the synthetic test's expectations are derived from the file, not typed.
RI-014: held. The test runs no git; the 8c9d8b3 copy is stored bytes; the clone is not shallow (`false`).
RI-016: held. Mutants ran only through scripts/mutants.py at bbc0325 with FILE sha256 lines equal to the commit, CLEAN 0 lines, BASE exit 0 with 49 ids, and the same ids per row (no IDS CHANGED).
RI-017: open (this item). Guardrail built in tests/test_md_comments.py; M1 KILLED at bbc0325; GUARDED when merged and M1 is killed on main (A1).
Also applied: RI-002 (absent inputs fail with a reason: test_missing_inputs), RI-006 (mutant count copied from ROWS), RI-008 (python3.11 compile), RI-010 (conjunct --check exit 0 below), RI-012 (code-span negatives), RI-015 (bytecode guard line above).
