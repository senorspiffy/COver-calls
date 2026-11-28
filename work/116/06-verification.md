# 06 Verification - 116
Verdict: PASS (round 1; earlier rounds: none. An earlier I3 run was cut off by an API error before writing anything; nothing of it is reused)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3

Worktrees in it (both `git worktree add --detach` at c863bf0): `wt` (step 0, full suite, whole-output check) and `mut`
(mutants). No stash, no checkout switch in the main checkout (I2 for 118 builds there). Bytecode dir for non-mutant runs:
/tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-3nc43gjq; each mutant has its own `pyc-M-*` dir.

## I1 audit (plan vs research)
04 follows 03 (Status READY) step by step; its Rule trace has a row for every 03 map step, new text and missing input, none
DROPPED. The five changes C1-C5 are each sourced and none weakens 03:
- C1 (step 0 via 117's `--added` CLI instead of a hand sequence): sourced to work/117/05 and the CLI on HEAD; 0b kept as a
  recorded cross-check. Same decision inputs as 03 0a-0d.
- C2 (broad pattern `parse_request` decides): stricter than 03, can only over-keep (fail-safe); sourced to 117's
  `added_hits` docstring ("Line-based ...").
- C3 (step 1 re-grep over HEAD and working tree, `'*.py'`): sourced to git-scm.com git-grep; wider than 03.
- C4 (P-DOC wrapped over 2 lines): same words; pins are on the whitespace-normalised docstring.
- C5 (suite B + 1): arithmetic -1 + 2 = +1 matches 03's test counts.
No unsourced additions. No rule the person follows (001) changes: process tooling only (scripts/check_pipeline.py and its
test), so no 001 edit or request is needed.

## I2 audit (build vs plan)
`git show c863bf0 -- scripts tests` checked line by line against 04 Files (remove path):
- parse_request docstring = P-DOC word for word (2 lines, C4); `who = re.match(...)` line deleted; inner value
  `(re.findall(r"\d\d", waived.group(1)), waived.group(0).strip()) if waived else ([], "")`. Matches.
- `_build_waived`: `_, _, (steps, _)`; sentence "The anchor implies who == "person"." replaced by BW-DOC "The anchor requires
  `(person, `."; rest of docstring unchanged. Matches.
- `_person_waived_before_i2`: `scope, _, (waived, _)`. `classify`: `scope, opened, (waived, waived_line)`. Matches.
- Module docstring L15-21 and D-110 text unchanged; `[0]`-only callers unchanged.
- tests: inbox test 2-target with `assert waived == [] and line == ""`; defers test deleted;
  `test_parse_request_inner_is_steps_and_line` has every 03 step 2 assert (2-tuple, `([], "")`, P-DOC present /
  "removal deferred" absent, BW-DOC present / `who == "person"` absent); `test_d110_dating_clause_pinned` placed right after
  `test_check_pipeline_docstring_records_110_no_go` with 03 step 3's body and docstring. 110 test unchanged. Matches.
- Nothing under templates/, .claude/, ccbot/ changed (commit stat: 2 code files + 05 + log line).

Step 0 re-run by me (worktree `wt` at c863bf0, after `git fetch origin`):
```
$ git rev-parse --is-shallow-repository
false
$ git config --get-all remote.origin.fetch
+refs/heads/*:refs/remotes/origin/*
$ git fetch origin; echo "fetch exit $?"
fetch exit 0
$ git merge-base --is-ancestor origin/main HEAD; echo "0b exit $?"
0b exit 0
$ git branch -r --no-merged HEAD
  origin/claude/project-thread-f64g3k
  origin/daily-fixes/2026-11-27
$ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS python3 scripts/check_pipeline.py --added '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(|parse_request\(.*\)\[2\]' -- scripts tests; echo "added-N exit $?"
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
origin/daily-fixes/2026-11-27: k = 0 (bases c863bf0)
added-N exit 0
$ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS python3 scripts/check_pipeline.py --added 'parse_request' -- scripts tests; echo "added-B exit $?"
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
origin/daily-fixes/2026-11-27: k = 0 (bases c863bf0)
added-B exit 0
```
n = 2 here vs 05's n = 1: from c863bf0, origin/daily-fixes/2026-11-27 (now a45cf04: 118 I1 and 115 I2 commits after 116's
build) is not merged into the worktree's HEAD, so it is listed; its added lines since c863bf0 hold no `parse_request`
(k = 0 under N and B). The decision is unchanged: REMOVE, all refs computed, k = 0, origin/main merged (0b exit 0, not
listed: consistent).

Step 1 / post-edit greps at c863bf0: `git grep -n parse_request HEAD -- '*.py'` lists 2-target unpacks only
(L665 `_build_waived`, L677 `_person_waived_before_i2`, L786 `classify`, tests L1974), `[0]`-only callers L765, L773,
L1328, L2225, and the new test's `[2]` asserts (L6055, L6057, comparisons, not unpacks).
`grep -rnE '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(' scripts tests` → exit 1 (none). `grep -nw who scripts/check_pipeline.py`
→ 6 lines (16, 17, 21, 637, 650, 662), all prose, 0 code lines, as 05 says.

Connectivity check re-done: no new function; the 2-tuple inner value is read by all 3 unpacking callers and the inbox test;
both new tests are collected and pass; no Waived line → `([], "")` pinned. Missing-data grep reasons in 05: no ccbot/ change,
0 new hits on added lines; agreed (diff adds no default, no `or 0`/`else 0`; the old `else ([], "", "")` default only lost a
field). RI-012: this item adds no text-matching classifier; the docstring pins are exact substrings with negative asserts
on the removed text.

Whole-output check (03 step 4), worktree `wt`, base = `git show bb07574:scripts/check_pipeline.py` (c863bf0's parent), then head:
```
base exit 0
head exit 0
$ diff wo-base.txt wo-head.txt; echo "diff exit $?"
diff exit 0
141 lines; 116 line in both: "116: in progress (FULL: next 06)"
```

`python3 scripts/check_handoff.py 116` (exit 0):
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 47
totals line: 47 rows -> 38 as-is, 9 fixed, 0 removed
PASS
```

## Tests re-run (output)
Full suite, worktree `wt` at c863bf0, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-3nc43gjq python3 -m pytest -q -p no:cacheprovider`:
```
........................................................................ [ 94%]
..............................................................           [100%]
1141 passed, 1 skipped in 255.50s (0:04:15)
```
Same count as 05 (1141 passed, 1 skipped). Second run with `-rs`: `1141 passed, 1 skipped in 233.06s (0:03:53)`; the skip is
`tests/test_calendar.py:110: could not import 'exchange_calendars'`.
`tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran (python3.11 at /usr/bin/python3.11; python3.10 absent): 1 passed, not skipped.

Mutants (worktree `mut`, each edit asserted to match once, file restored from an in-memory copy, `python3 -m pytest -q -p
no:cacheprovider tests/test_pipeline_check.py`, `PYTHONDONTWRITEBYTECODE=1` and a new `PYTHONPYCACHEPREFIX` per mutant set on
the command's env; `git status --short` after all: clean). Env check output for the first mutant
(`python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'` under that env), the others alike:
```
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-b1-ki4usajc
M-b1: match 1, exit 1, 16 failed, 584 passed in 176.78s (0:02:56)
    FAILED tests/test_pipeline_check.py::test_waived_steps_are_excused_and_printed
    FAILED tests/test_pipeline_check.py::test_batch_person_waiver_before_i2_excused[FULL]   ... 14 more
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-b2-n2si01eb
M-b2: match 1, exit 1, 21 failed, 579 passed in 154.50s (0:02:34)
    FAILED tests/test_pipeline_check.py::test_build_waiver_needs_person_date_and_all_three[...]   ... 20 more
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-d1-3w567zh5
M-d1: match 1, exit 1, 1 failed, 599 passed in 127.20s (0:02:07)
    FAILED tests/test_pipeline_check.py::test_parse_request_inner_is_steps_and_line
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-d2-3uaxtbbg
M-d2: match 1, exit 1, 1 failed, 599 passed in 138.58s (0:02:18)
    FAILED tests/test_pipeline_check.py::test_parse_request_inner_is_steps_and_line
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-4b-p37a_8gt
M-4b: match 1, exit 1, 1 failed, 599 passed in 135.11s (0:02:15)
    FAILED tests/test_pipeline_check.py::test_d110_dating_clause_pinned - assert ...
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-4c-u464txb3
M-4c: match 1, exit 1, 1 failed, 599 passed in 139.15s (0:02:19)
    FAILED tests/test_pipeline_check.py::test_d110_dating_clause_pinned - assert ...
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-116-r1-jxnz_ev3/pyc-M-x3-4csf1jda
M-x3: match 1, exit 1, 279 failed, 321 passed in 182.69s (0:03:02)
    FAILED tests/test_pipeline_check.py::test_build_without_research_is_skipped   ... 278 more
```
M-x3 is my own: parse_request returns the old 3-element inner value again (`..., "") if waived else ([], "", "")`), i.e. the
removal undone at the source; the 2-target callers fail loudly. M-b3 (classify) was not re-run: M-x3 covers the same
mismatch at classify plus every other caller, and 05's M-b3 gave 260 failed. All 7 killed, each by its expected killer; M-4b
and M-4c each give exactly 1 failed (`test_d110_dating_clause_pinned`), which meets the request's "M-4b fails a named pin".
At c863bf0 `test_repo_pipeline_has_no_skipped_items` does not fail, so the 05 baseline extra failure is gone, as 05 said.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat bb07574 c863bf0`: logs/implementation/2026-11-28.md, scripts/check_pipeline.py, tests/test_pipeline_check.py, work/116/05-build-report.md; no ccbot/, config/ or data/ file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-002, RI-009, RI-010, RI-011, RI-012, RI-015 (RI-001 ESCALATED: every count in this file is measured by command today (n = 2, k = 0 under N and B, 4 unpack sites, 6 `who` prose lines, 1141 passed); RI-014 OPEN: clone not shallow, refspec full, fetch exit 0 before `--added`; RI-002: no default added, the removed tuple field leaves no silent value; RI-009/RI-015: own mkdtemp dir, detached worktrees, no stash, env check pasted, fresh pyc dir per mutant; RI-010: P-DOC, BW-DOC and the D-110 clause each pinned and killed by a mutant; RI-011: `--added` handled each ref's single base; RI-012: no text classifier added, pins are exact substrings with negatives)

## Pipeline line (step 2)
check_pipeline line: `116: awaiting A1 (FULL)` (main checkout at a45cf04 + this 06/07 and my --log line, exit 0; SKIPPED: none, INCOMPLETE: none)

## Sent back / sent to Audit
PASS, sent to Audit: work/116/07-audit-task.md. No problems sent back.
