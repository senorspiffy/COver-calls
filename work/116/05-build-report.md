# 05 Build report - 116
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-116-r1-2n3_h80o

Worktrees in it (both `git worktree add --detach`): `base` at 979ea88 (base suite), `mut` at 979ea88 then
`git checkout --detach bb07574` inside the scratch worktree only (mutants). No stash, no checkout switch in the main checkout.

Built on 979ea88 (pre-edit HEAD). While I built, HEAD moved to bb07574 (fc050d7 114 A1 PASS, 4869293 117 I3 PASS,
bb07574 117 A1 PASS; `git diff --stat 979ea88 bb07574 -- scripts tests ccbot config templates .claude` printed nothing,
exit 0: work/ and logs/ only).

## Pre-build check (item 116)
Run from the repo root before any edit.
```
--- 0-pre
$ grep -c -- "--added usage" scripts/check_pipeline.py
1
$ python3 scripts/check_pipeline.py --added
--added usage: python3 scripts/check_pipeline.py --added '<regex>' -- <path>... (item 117)
noargs exit 2
--- 0a
$ git rev-parse --is-shallow-repository
false
$ git config --get-all remote.origin.fetch
+refs/heads/*:refs/remotes/origin/*
$ git fetch origin; echo "fetch exit $?"
fetch exit 0
--- 0b (record)
$ git merge-base --is-ancestor origin/main HEAD; echo $?
0
--- 0d-N
$ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS python3 scripts/check_pipeline.py --added '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(|parse_request\(.*\)\[2\]' -- scripts tests; echo "added-N exit $?"
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
added-N exit 0
--- 0d-B
$ env -u GIT_EXTERNAL_DIFF -u GIT_DIFF_OPTS python3 scripts/check_pipeline.py --added 'parse_request' -- scripts tests; echo "added-B exit $?"
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
added-B exit 0
```
Decision: REMOVE `who`. 0-pre met (1, exit 2); fetch exit 0; 0b exit 0 (origin/main merged, so not listed: consistent);
added-B exit 0 and its only ref line reads `k = 0`. Build-day count (2026-11-28): n = 1 open ref, k = 0 under both N and B.

Step 1 (`git grep -n parse_request HEAD -- '*.py'`, exit 0; `git grep -n parse_request -- '*.py'`, exit 0; the two lists
are equal after stripping `HEAD:`, `diff` printed nothing):
```
HEAD:scripts/check_pipeline.py:560:# Item 093: request.md's `Waived:` line (group 1 = step numbers, group 2 = the rest; parse_request reads
HEAD:scripts/check_pipeline.py:635:def parse_request(text):
HEAD:scripts/check_pipeline.py:669:    _, _, (steps, _, _) = parse_request(text)
HEAD:scripts/check_pipeline.py:676:    Reads only the first `Waived:` line (parse_request's rule; a later person-dated line never counts,
HEAD:scripts/check_pipeline.py:681:    scope, _, (waived, _, _) = parse_request(req_text)
HEAD:scripts/check_pipeline.py:769:    if any(texts[i] is not None and parse_request(texts[i])[0] in ("FULL", "FAST") for i in built):
HEAD:scripts/check_pipeline.py:777:        elif parse_request(texts[i])[0] == "RESEARCH ONLY" and not _build_waived(texts[i]):
HEAD:scripts/check_pipeline.py:790:    scope, opened, (waived, waived_line, _) = parse_request(req_text)
HEAD:scripts/check_pipeline.py:1332:    research_only = parse_request(req_text)[0] == "RESEARCH ONLY"
HEAD:scripts/check_pipeline.py:2229:        if req_why is None and parse_request(req_text)[0] == "RESEARCH ONLY":   # gap (r): 062's
HEAD:tests/test_pipeline_check.py:1974:    scope, _, (waived, line, who) = cp.parse_request(text)
HEAD:tests/test_pipeline_check.py:6044:def test_parse_request_docstring_defers_who_removal():
HEAD:tests/test_pipeline_check.py:6045:    """Item 113 step 2-alt: step 0 found origin/main unpacking parse_request's inner value into 3 targets, so
HEAD:tests/test_pipeline_check.py:6047:    doc = " ".join(_cp().parse_request.__doc__.split())
```
3-target sites = 4, as expected: `_build_waived` L669, `_person_waived_before_i2` L681, `classify` L790,
`test_inbox_quoted_scope_and_waiver_are_not_read` L1974. No `[2]` site. `[0]`-only callers L769, L777, L1332, L2229 unchanged.

## Changes made (file: what changed)
File counts by command:
- `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'` → 0 new
- `git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'` → 2 changed

1. scripts/check_pipeline.py (remove path)
   - `parse_request` docstring is P-DOC (2 physical lines, C4); the `who = re.match(...)` line is deleted; the inner value is
     `(re.findall(r"\d\d", waived.group(1)), waived.group(0).strip()) if waived else ([], "")`.
   - `_build_waived`: `_, _, (steps, _) = parse_request(text)`; the sentence "The anchor implies / who == "person"." is BW-DOC
     "The anchor requires / `(person, `." (rest of the docstring unchanged).
   - `_person_waived_before_i2`: `scope, _, (waived, _) = parse_request(req_text)`.
   - `classify`: `scope, opened, (waived, waived_line) = parse_request(req_text)`.
   - Module docstring (L15-20 `<who>` text, D-110) unchanged.
2. tests/test_pipeline_check.py
   - `test_inbox_quoted_scope_and_waiver_are_not_read`: 2-target unpack, `assert waived == [] and line == ""`.
   - `test_parse_request_docstring_defers_who_removal` deleted; `test_parse_request_inner_is_steps_and_line` added in its place
     (asserts from 03 step 2).
   - `test_d110_dating_clause_pinned` added right after `test_check_pipeline_docstring_records_110_no_go`, body and docstring
     as 03 step 3. The 110 test is unchanged.

Post-edit greps:
```
$ grep -nE '\(\w+, \w+, \w+\) = (cp\.)?parse_request\(' scripts tests -r; echo "3-target grep exit $?"
3-target grep exit 1
$ grep -nw who scripts/check_pipeline.py
16:FAST line (no who, or another who) makes the item SKIPPED (item 042).
17:A `Waived: <steps> (<who>, <date>: <why>)` line in request.md excuses those steps; it is
21:check, not proof of who wrote it. `person` is case-sensitive (fails safe); the date is not
637:    `who` removed: no gate read it since 105 (item 116)."""
650:    Waived line is never read. This is a format check on the documented form, not proof of who wrote it.
662:    This is a format check on the documented form, not proof of who wrote it. The anchor requires
$ grep -cw who scripts/check_pipeline.py
6
```
6 lines, all prose (module docstring 3, `_person_dated` 1, `_build_waived` 1, P-DOC 1), 0 code lines, as planned.

## Connectivity check
- [x] every new function/rule is used: no new function. The 2-tuple inner value is read by all 3 unpacking callers and the
  edited inbox test; the two new tests are collected (in the 1141 passed).
- [x] every input has a source, every output has a consumer: `waived` / `waived_line` still feed classify's SKIPPED/excused
  text and `_build_waived` / `_person_waived_before_i2`; whole-output diff below shows no output change.
- [x] every branch ends in a defined result: no Waived line → `([], "")`, pinned by the second assert of
  `test_parse_request_inner_is_steps_and_line`. Step 0 had no not-computed branch on the build day; each would have kept `who`.
- [x] no leftover TODOs or unused files: `git diff | grep -n TODO` none; 0 new files.
- Missing-data grep `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`:
  38 hits, all pre-existing; this item does not touch ccbot/, so 0 new or changed hits. On the added lines of `git diff`
  (same pattern plus `: float = ` and `[<>]`): 0 hits (grep exit 1). No dataclass field and no `>`/`<` test added.
- `python3.11 -m py_compile scripts/check_pipeline.py` → exit 0 (RI-008).

## Test output (pasted, not summarized)
Base suite at 979ea88 in scratch worktree `base` (`PYTHONDONTWRITEBYTECODE=1`, fresh `PYTHONPYCACHEPREFIX`, `-p no:cacheprovider`):
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1139 passed, 1 skipped in 178.22s (0:02:58)
```
The one failure is item 071's expected line: at 979ea88, 117's committed 06 was `I3 FAIL` (7418402). Not a defect of this build.

Build suite, `python3 -m pytest -q` from the repo root (main checkout, HEAD bb07574 + this build's 2 files):
```
........................................................................ [ 88%]
........................................................................ [ 94%]
..............................................................           [100%]
1141 passed, 1 skipped in 112.41s (0:01:52)
```
Suite: 1141 passed, 1 skipped in 112.41s (0:01:52)

Count check: base 1140 collected-and-run (1139 + 1 failed) → build 1141 = B + 1 (−1 deleted, +2 added), skips 1 → 1.
`test_repo_pipeline_has_no_skipped_items` passes on the build because 117 is now I3 PASS / A1 PASS (bb07574).
Census tests (`test_git_call_census`, `test_read_census`, `test_from_site_census`) are in the 1141 passed.

Mutants (scratch worktree `mut`, each edit asserted to match exactly once, file restored from an in-memory copy after each,
`python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py`, `PYTHONDONTWRITEBYTECODE=1`, fresh
`PYTHONPYCACHEPREFIX` per mutant). Round at 979ea88 (both build files copied in):
```
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-116-r1-2n3_h80o/pyc-M-b1-742el8ff
M-b1: match 1, exit 1, 17 failed, 583 passed in 106.39s (0:01:46)
    FAILED tests/test_pipeline_check.py::test_waived_steps_are_excused_and_printed
    FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
    FAILED tests/test_pipeline_check.py::test_batch_open_round_and_no_line_before_i2
    FAILED tests/test_pipeline_check.py::test_batch_no_line_before_i2_strict_from_090[990-INCOMPLETE: none]
    FAILED tests/test_pipeline_check.py::test_batch_no_line_before_i2_strict_from_090[089-INCOMPLETE: none]
    FAILED tests/test_pipeline_check.py::test_batch_person_waiver_before_i2_excused[FULL]
    ... 11 more
M-b2: match 1, exit 1, 22 failed, 578 passed in 110.75s (0:01:50)
    FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
    FAILED tests/test_pipeline_check.py::test_branch_skipped_wins_over_branch_fail
    FAILED tests/test_pipeline_check.py::test_build_waiver_needs_person_date_and_all_three[Waived: 04 05 06 (person, 2026-11-13: ok)-True]
    FAILED tests/test_pipeline_check.py::test_build_waiver_needs_person_date_and_all_three[Waived: 02 04 05 06 (person, 2026-11-13: ok)-True]
    FAILED tests/test_pipeline_check.py::test_build_waiver_needs_person_date_and_all_three[Waived: 04 (person, 2026-11-13: x)-False]
    FAILED tests/test_pipeline_check.py::test_build_waiver_needs_person_date_and_all_three[Waived: 04 05 06 (I2, 2026-11-13: person said ok)-False]
    ... 16 more
M-b3: match 1, exit 1, 260 failed, 340 passed in 131.36s (0:02:11)
    FAILED tests/test_pipeline_check.py::test_build_without_research_is_skipped
    FAILED tests/test_pipeline_check.py::test_result_before_fact_check_is_skipped
    FAILED tests/test_pipeline_check.py::test_complete_in_progress_and_fast_scope
    FAILED tests/test_pipeline_check.py::test_fast_scope_never_skips_verification
    FAILED tests/test_pipeline_check.py::test_waived_steps_are_excused_and_printed
    FAILED tests/test_pipeline_check.py::test_fact_check_and_verification_waivable_only_by_person
    ... 254 more
M-d1: match 1, exit 1, 2 failed, 598 passed in 97.97s (0:01:37)
    FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
    FAILED tests/test_pipeline_check.py::test_parse_request_inner_is_steps_and_line
M-d2: match 1, exit 1, 2 failed, 598 passed in 101.39s (0:01:41)
    FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
    FAILED tests/test_pipeline_check.py::test_parse_request_inner_is_steps_and_line
M-4b: match 1, exit 1, 2 failed, 598 passed in 102.77s (0:01:42)
    FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
    FAILED tests/test_pipeline_check.py::test_d110_dating_clause_pinned - assert ...
M-4c: match 1, exit 1, 2 failed, 598 passed in 98.98s (0:01:38)
    FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
    FAILED tests/test_pipeline_check.py::test_d110_dating_clause_pinned - assert ...
```
`test_repo_pipeline_has_no_skipped_items` in every row above is the 979ea88 baseline failure (117 `I3 FAIL`, item 071).
M-4b/M-4c re-run after `git checkout --detach bb07574` inside the scratch worktree (no scripts/tests change between the two):
```
env check: True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-116-r1-2n3_h80o/pyc-M-4b-_4jut_rv
M-4b: match 1, exit 1, 1 failed, 599 passed in 98.38s (0:01:38)
    FAILED tests/test_pipeline_check.py::test_d110_dating_clause_pinned - assert ...
M-4c: match 1, exit 1, 1 failed, 599 passed in 98.47s (0:01:38)
    FAILED tests/test_pipeline_check.py::test_d110_dating_clause_pinned - assert ...
```
7 of 7 killed, each by its expected killer. M-b2 is killed by `test_build_waiver_needs_person_date_and_all_three` and
others, so the 113 04 C3 fallback assert was not needed and not added. M-4b and M-4c each give exactly 1 failed
(`test_d110_dating_clause_pinned`). `git -C <mut> status --short` after each round: only the 2 build files (restored to build text).

Whole-output check (03 step 4), same full clone (main checkout), base script = `git show 979ea88:scripts/check_pipeline.py`
in the scratch dir, run with `python3 -B` from the repo root one after the other:
```
base exit 0
head exit 0
$ diff wo-base.txt wo-head.txt; echo "diff exit $?"
diff exit 0
140 wo-base.txt
```
Output identical (140 lines; 116 reads `116: in progress (FULL: next 05)` in both); exit codes equal.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: scripts/check_pipeline.py, tests/test_pipeline_check.py; no ccbot/, config/ or data/ file)

## Deviations from plan
1. Base commit vs HEAD: the plan's base suite ran at the pre-edit commit 979ea88, where `test_repo_pipeline_has_no_skipped_items`
   failed (117 I3 FAIL, item 071). HEAD then moved to bb07574 (work/ and logs/ only), so the build suite has that test
   passing and reads 1141 passed vs base 1139 passed + 1 failed. B + 1 holds on the run count (1140 → 1141).
2. M-4b/M-4c at 979ea88 gave 2 failed (the item 071 baseline plus the pin). I re-ran both at bb07574 in the scratch worktree to
   show the plan's "exactly 1 failed"; both gave 1 failed. No code change.
3. The PR body section (03 step 5) is below for the orchestrator to paste. I did not push or open/edit a PR.

### Rule text for your review (item 116)
- P-DOC (parse_request docstring, word for word):
  `(scope, date, (waived steps, first Waived: line)) from request.md text.`
  `` `who` removed: no gate read it since 105 (item 116).``
- BW-DOC (`_build_waived` docstring sentence, replaces "The anchor implies who == "person"."): ``The anchor requires `(person, `.``
- D-110 pin: no text change; `test_d110_dating_clause_pinned` pins "These figures are as of 4404a28 and go stale as work/ grows".
- Step 0 output: 0-pre 1 / exit 2; fetch exit 0; 0b exit 0; N `origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)`,
  added-N exit 0; B `origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)`, added-B exit 0.

## Recurring issues checked (item 013)
Open or ESCALATED entries checked against this output:
- RI-001 (ESCALATED): every count is measured by command today (n = 1, k = 0 under N and B; 4 sites; 6 `who` prose lines;
  phrase pin 1 → 0 under M-4b/M-4c) or dated. No unmeasured "always/every".
- RI-014 (OPEN): clone is not shallow (`false`), refspec is full, fetch exit 0; `--added` enforces both itself.
GUARDED entries touched: RI-002 (no value defaulted; uncomputable step 0 would have kept `who`; 0 new grep hits), RI-006 (file
counts by command), RI-008 (py_compile 3.11 exit 0), RI-009 (scratch worktrees in my own mkdtemp dir, no stash, no main-checkout
switch), RI-010 (P-DOC, BW-DOC, D-110 each pinned and mutated), RI-011 (`--added` merge-base handling, 1 base here),
RI-012 (exact substrings plus negative asserts), RI-015 (env check lines pasted, fresh pycache prefix per mutant).

RI-001: ESCALATED, unchanged (counts measured by command in this item).
RI-014: OPEN, unchanged (full clone; `--added` refuses shallow/single-branch).
RI-010: GUARDED, unchanged (D-110 clause now pinned: M-4b/M-4c each 1 failed).
