# 05 Build report - 130
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7

Base: branch daily-fixes/2026-11-29. HEAD at build start 63f4dc1; it moved during the build to 7fdff82 (I3 and A1 step commits for 126: `git diff --stat 63f4dc1 7fdff82` lists only logs/audit/2026-11-30-126.md, logs/implementation/2026-11-30.md, work/126/06-verification.md, work/126/07-audit-task.md, none of which this item touches). Python 3.13.18 for pytest, python3.11 for py_compile. One worktree `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/wt` (`git worktree add --detach` at 63f4dc1 plus this build's four files, `cmp` equal to the main checkout before and after the mutant run). Bytecode dirs `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/pyc-qxpom14e` (first run, stopped) and `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/pyc-kwq65up9` (the reported run), both made by mkdtemp inside the scratch dir. No `git stash`, no checkout switch, no other item's file touched.

Recurring issues checked (item 013), open or ESCALATED first:
- RI-001 (ESCALATED): the one filter rule (round >= LOOP_LIMIT + 1 needs a line) has a re-run count on repo data: the real run below gives exactly one entry (122), and `test_loop_limit_on_repo_data` pins k(122, I2) >= 4, k(122, I3) >= 4, k(002, I1/I2/I3) = 3, k(069, I2) = 3, k(070, I3) = 3 (passes on this checkout).
- RI-014 (OPEN): no git in the new code; every read goes through `_read` (via `_item_lines`). Unreadable log: `LOOP LIMIT: not checked (...)` (F11) and `--log` refused (L5); unreadable request.md: not-checked entry (F17) and refused (L6). Never `none`.
- RI-016 (OPEN): 130 >= MUTANT_ROWS_FROM. Item 124's shared runner is not on HEAD (124 is in progress), so a scratch runner was used: unmutated BASE run first (exit 0), the same 39 collected ids asserted on every row, sha256 of all four build files checked against the main checkout before every row, the target restored after each row, `cmp` after. `Mutant rows:` equals the fenced `ROWS` line (24).
- RI-002 (GUARDED): no value defaulted on absent data; see the missing-data grep below.
- RI-004/RI-005 (GUARDED): 03's Self-check arithmetic matches the measured results (F1 none, F2 round 4, F4 round 5 only, F5 round 4 only, 122 real run round 4: I2, I3; `--log I2 122` refused as round 5).
- RI-006 (GUARDED): every count here is pasted from a command (file counts, pytest lines, ROWS line).
- RI-007 (GUARDED): the person-only go-ahead now has a dated, checkable form; this build writes no line for 122.
- RI-008 (GUARDED): `python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py` exit 0. Only `re.fullmatch` and `date.fromisoformat` on a pre-matched `YYYY-MM-DD` are used.
- RI-010 (GUARDED): the duty (loop limit) has a field (request.md line) and a check (LOOP LIMIT, `--log` refusal).
- RI-012 (GUARDED): LOOP_LINE fullmatch on column-0 `_md_lines` "out" rows, ASCII `[0-9]`; negatives N1-N11 pass.
- RI-015 (GUARDED): every mutant/probe command set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX; env-check line pasted above the mutant results.
- RI-009 (GUARDED): mutants and probes only in the scratch worktree; no `git stash`.

## Step 0 (preconditions, after `git fetch origin`)
```
$ git merge-base --is-ancestor e320e06 HEAD; echo anc=$?
anc=0
$ python3 scripts/check_pipeline.py   (before any edit; lines other than `NNN: complete` shown)
001: LEGACY (RESEARCH ONLY before 07-audit-task existed (item 021))
004: LEGACY (07 is combined in work/003/07-audit-task.md)
005: LEGACY (07 is combined in work/003/07-audit-task.md)
006: LEGACY (07 is combined in work/003/07-audit-task.md)
007: LEGACY (07 is combined in work/003/07-audit-task.md)
008: LEGACY (07 is combined in work/003/07-audit-task.md)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
124: in progress (FULL: next 05)
125: in progress (FULL: next 05)
126: in progress (FULL: next 06)
130: in progress (FULL: next 05)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (1 days)
  origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: none
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: none
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
(exit 1)
```
`RULES BRANCH: none`, so nothing to build on. Builds are one at a time (b): this build touched scripts/check_pipeline.py and tests/test_pipeline_check.py while no other item's I2/I3 edits to them were uncommitted (`git status` showed only this build's four files throughout).

Rule files this branch and its unmerged base change:
```
$ git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py
 .claude/agents/a1-auditor.md  |   3 +-
 .claude/agents/i1-reviewer.md |   2 +-
 .claude/agents/i2-builder.md  |   4 +-
 .claude/agents/i3-verifier.md |   2 +-
 .claude/commands/run-item.md  |   2 +-
 scripts/check_pipeline.py     | 331 ++++++++++++++++++++++++++++++++++++++----
 templates/build-plan.md       |   6 +
 templates/build-report.md     |   3 +
 templates/daily-audit.md      |   2 +
 templates/research-handoff.md |   1 +
 templates/verification.md     |   2 +
 11 files changed, 325 insertions(+), 33 deletions(-)
```

## Changes made (file: what changed)
- scripts/check_pipeline.py:
  - Constants after SEND_BACK: `LOOP_LIMIT = 3` (comment cites run-item.md L15 and logs/audit/2026-11-28.md L117), `LOOP_FORM`, `LOOP_LABEL`, `LOOP_LINE` (fullmatch only, ASCII `[0-9]`), exactly as 04 Files 1.
  - `_loop_allowed(req_text)` -> (allowed set, bad count): `_md_lines` "out" rows starting with `Loop limit:` at column 0; fullmatch plus `date.fromisoformat`.
  - `loop_limit_items(logs, work)` -> (entries, not_checked): k per (ID, agent) from `_item_lines` (no format filter), union of rounds 4..k over the six agents (AGENT order R1..I3), entry string exactly 04 C2; unreadable log -> not_checked; unreadable request.md -> not-checked entry; IDs without request.md not listed.
  - `_loop_refusal(agent, item)`: the `--log` check (n = k + 1; request.md read only when n >= 4; unreadable log or request.md refuses with "round not counted (item 130)"; else the 03 step-4 message with n filled in from LOOP_FORM). Called in `write_log` right after the `elif sent:` block (after the 086/090 refusals), before `now = ...`. `write_log` docstring names it.
  - `main()`: `LOOP LIMIT:` line right after `A1 FAIL:`; `or loop_entries or loop_nc` added to the exit expression.
  - Module docstring: the `LOOP LIMIT (item 130, exit 1; RI-007)` paragraph with the rule, one line per round, one line covers every step's Nth round, only from the person's own words, format check not proof, `person` case-sensitive, ASCII digits, real date, and gaps (i)-(iii).
- tests/test_pipeline_check.py: 23 new test functions (39 collected ids with the 13 parametrized negatives), helpers `_loop`, `_loop_run`, `_loop_log_item` and the LOOP_* constants, at the end of the file; one assert `"LOOP LIMIT: none" in lines` in `test_repo_pipeline_has_no_skipped_items`; one fixture line in `test_log_i2_untimed_refused_from_090` (C6, see Deviations).
  Map to 04: F1/F2 `test_loop_limit_boundary_3_and_4`; F3/F4/F5 `test_loop_limit_one_line_per_round`; F6 `test_loop_limit_done_fixture_4_send_backs`; F7 `test_loop_limit_one_line_covers_every_step`; F8 (+ union) `test_loop_limit_counts_r_steps_and_unions_agents`; F9 `test_loop_limit_line_in_05_does_not_count`; F10 (99:99 time) `test_loop_limit_malformed_line_counts_as_round`; F11 `test_loop_limit_unreadable_log_not_checked`; F12/F13 `test_loop_limit_duplicates_and_other_ids`; F14 `test_loop_limit_open_branch_not_checked` (NO_GIT); F15 `test_loop_limit_unlogged_handoff_loops_not_counted`; F16 `test_loop_limit_no_logs_dir_is_none`; F17 `test_loop_limit_unreadable_request_not_checked`; F18 `test_loop_limit_bad_line_only`; N1-N11, N3b, N9b `test_loop_limit_negative_forms[...]` (unit `_loop_allowed` value and report line each); positive forms `test_loop_allowed_positive_forms`; L1 `test_loop_log_refused_without_line`; L2/L3 `test_loop_log_written_with_line`; L4 `test_loop_log_i3_covered_by_round_line`; L5 `test_loop_log_unreadable_log_refused`; L6/L8 `test_loop_log_unreadable_request_refused_at_4_not_at_3`; L7 `test_loop_log_refusal_order_090_first`; C5 `test_loop_form_in_rule_files`; docstring `test_loop_limit_doc_names_gaps`; C4 `test_loop_limit_on_repo_data`.
- .claude/commands/run-item.md L15: the 03 step-6 sentence after "Stop after 3 loops on the same step and report to the person." (RULE_PATHS: needs the person's OK in PR review).
- templates/request.md: the optional `Loop limit:` comment after the Waived comment (RULE_PATHS: needs the person's OK in PR review).

File counts (from the commands, before writing this file):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
4
```
New: 0. Changed: 4.

## Connectivity check
- [x] every new function/rule is used: `_loop_allowed` is called by `loop_limit_items` and `_loop_refusal`; `loop_limit_items` by `main`; `_loop_refusal` by `write_log`; LOOP_LIMIT/LOOP_FORM/LOOP_LABEL/LOOP_LINE by those functions; LOOP_FORM text is in run-item.md, templates/request.md and the docstring (`test_loop_form_in_rule_files`).
- [x] every input has a source, every output has a consumer: inputs logs/research, logs/implementation (`_item_lines`) and work/<ID>/request.md (`_read`); outputs the `LOOP LIMIT:` report line (read by run-item's end-of-item check and A1) and exit 1, and the `--log` refusal (exit 2, stderr) read by the step that logs.
- [x] every branch ends in a defined result: no lines -> none (F16); k <= 3 -> none; missing round -> entry; bad line -> entry; unreadable log -> not checked (exit 1); unreadable request.md -> not-checked entry; `--log` n <= 3 -> written without reading request.md (L8); n >= 4 allowed -> written (L2, L4); not allowed -> refused (L1, L3); unreadable -> refused (L5, L6).
- [x] no leftover TODOs or unused files: `git diff | grep -n TODO` gives nothing; no new file in the repo.

Missing-data policy:
```
$ grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l
38
$ git diff --stat -- ccbot/
(empty)
```
No ccbot/ file changed, so none of the 38 hits is new or changed. The same pattern on this build's diff of scripts/check_pipeline.py has two new hits:
- `real = m is not None and bool(dt.date.fromisoformat(m[2]))`: not a default; no match means `real = False`, i.e. a bad line that allows nothing (blocks).
- `... or stash_bad or loop_entries or loop_nc else 0`: the exit expression; 0 only when every check is clean, as before.
No dataclass was added (no numeric field default). The only `<`/`<=` tests are on ints (`n < LOOP_LIMIT + 1`, rounds), never NaN. Feasibility numbers: real run below gives exactly 1 entry (122, round 4: I2, I3), as 03 step 7 and 04 Expected result predict; repo counts pinned by C4 (k(122, I2) >= 4, k(122, I3) >= 4, 002 = 3/3/3, 069 I2 = 3, 070 I3 = 3).

## Test output (pasted, not summarized)
C6 audit, full suite after the code change and before any new test (the one new failure is the 4-line fixture fixed in Deviations 1):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
FAILED tests/test_pipeline_check.py::test_log_i2_untimed_refused_from_090 - A...
2 failed, 1336 passed, 1 skipped in 150.35s (0:02:30)
```
```
E           AssertionError: ('in 3.21s (note)', '--log refused: this would be I2 round 4 of work/990, past run-item\'s 3-loop limit; the person\'s go-ahead goes in work/990/request.md as "Loop limit: round 4 allowed (person, <YYYY-MM-DD>)" (item 130)
```
RI-008:
```
$ python3.11 -m py_compile scripts/check_pipeline.py tests/test_pipeline_check.py; echo py311=$?
py311=0
```
Final full suite (after this file was written, from the repo root):
```
$ python3 -m pytest -q
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1374 passed, 1 skipped in 133.14s (0:02:13)
```
Suite: 1 failed, 1374 passed, 1 skipped in 133.14s (0:02:13)

`test_repo_pipeline_has_no_skipped_items` fails only because HEAD has `I3 FAIL: 122` and `A1 FAIL: 126` (126's 07 `A1 result: FAIL`, committed in 7fdff82 during this build) and, from this build, `LOOP LIMIT: 122`: items sent back (item 071) plus 122's missing person line (04 Expected result). Expected, not a defect of this build.

Real repo after the build:
```
$ python3 scripts/check_pipeline.py   (selected lines; exit 1)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
130: in progress (FULL: next 05)
RULES BRANCH: none
I3 FAIL: 122
A1 FAIL: 126
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
UNREADABLE: none
SKIPPED: none
```
This is exactly the one entry 04 Expected result names. `--log` probe for 122, run in the scratch worktree (not the main checkout), nothing written (`git -C /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/wt status --porcelain -- logs` empty):
```
$ python3 scripts/check_pipeline.py --log I2 122 "1 files changed | tests 1 passed in 0.01s"
--log refused: this would be I2 round 5 of work/122, past run-item's 3-loop limit; the person's go-ahead goes in work/122/request.md as "Loop limit: round 5 allowed (person, <YYYY-MM-DD>)" (item 130)
exit=2
$ python3 scripts/check_pipeline.py --log I3 122 "PASS | sent to audit: yes"
--log refused: this would be I3 round 5 of work/122, past run-item's 3-loop limit; the person's go-ahead goes in work/122/request.md as "Loop limit: round 5 allowed (person, <YYYY-MM-DD>)" (item 130)
exit=2
```

Mutants. Runner `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/runner.py` (scratch, item 124's runner is not on HEAD): sha256 of scripts/check_pipeline.py, tests/test_pipeline_check.py, .claude/commands/run-item.md and templates/request.md in the worktree checked equal to the main checkout before every row (the mutated file's pristine copy before mutation, the other three during the row); each anchor asserted to occur once; unmutated BASE run first, must exit 0; every row's collected ids asserted equal to BASE's (`tests/test_pipeline_check.py -k "loop or round_unreadable_log_refused or untimed_refused_from_090"`, 39 ids); file restored after each row. BASE is not a row. Env check, then the runner's whole output:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/pyc-kwq65up9 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/pyc-kwq65up9
```
Mutant rows: 24

| id | exit | outcome | pytest summary | failing tests (each passed in BASE) |
|---|---|---|---|---|
| m-ge5 | 1 | KILLED | 21 failed, 18 passed, 725 deselected in 13.88s | test_loop_limit_boundary_3_and_4, test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_done_fixture_4_send_backs, test_loop_limit_duplicates_and_other_ids, test_loop_limit_line_in_05_does_not_count, test_loop_limit_malformed_line_counts_as_round, test_loop_limit_negative_forms[N1 fenced-```\nLoop limit: round 4 allowed (person, 2026-11-29)\n```\n-0], test_loop_limit_negative_forms[N10 text after-Loop limit: round 4 allowed (person, 2026-11-29) per the card\n-1], test_loop_limit_negative_forms[N11 basic date-Loop limit: round 4 allowed (person, 20261129)\n-1], test_loop_limit_negative_forms[N2 indented-  Loop limit: round 4 allowed (person, 2026-11-29)\n-0], test_loop_limit_negative_forms[N3 comment-<!-- Loop limit: round 4 allowed (person, 2026-11-29) -->\n-0], test_loop_limit_negative_forms[N3b quoted-The person wrote Loop limit: round 4 allowed (person, 2026-11-29) in review.\n-0], test_loop_limit_negative_forms[N4 Person-Loop limit: round 4 allowed (Person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N5 I2-Loop limit: round 4 allowed (I2, 2026-11-29)\n-1], test_loop_limit_negative_forms[N6 no date-Loop limit: round 4 allowed (person)\n-1], test_loop_limit_negative_forms[N7 arabic digit-Loop limit: round \u0664 allowed (person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N8 leading zero-Loop limit: round 04 allowed (person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N9 month 13-Loop limit: round 4 allowed (person, 2026-13-45)\n-1], test_loop_limit_negative_forms[N9b Feb 30-Loop limit: round 4 allowed (person, 2026-02-30)\n-1], test_loop_limit_one_line_covers_every_step, test_loop_limit_one_line_per_round |
| m-gt4 | 1 | KILLED | 4 failed, 35 passed, 725 deselected in 11.86s | test_loop_log_i3_covered_by_round_line, test_loop_log_refused_without_line, test_loop_log_unreadable_request_refused_at_4_not_at_3, test_loop_log_written_with_line |
| m-only-k | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 11.42s | test_loop_limit_done_fixture_4_send_backs, test_loop_limit_one_line_per_round |
| m-any-N | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.88s | test_loop_limit_one_line_per_round |
| m-d-digit | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.65s | test_loop_limit_negative_forms[N7 arabic digit-Loop limit: round \u0664 allowed (person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N8 leading zero-Loop limit: round 04 allowed (person, 2026-11-29)\n-1] |
| m-d-digit-date | 0 | SURVIVED | 39 passed, 725 deselected in 10.88s | - |
| m-match | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.85s | test_loop_limit_negative_forms[N10 text after-Loop limit: round 4 allowed (person, 2026-11-29) per the card\n-1] |
| m-search | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.80s | test_loop_limit_negative_forms[N10 text after-Loop limit: round 4 allowed (person, 2026-11-29) per the card\n-1] |
| m-no-out | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.68s | test_loop_limit_negative_forms[N1 fenced-```\nLoop limit: round 4 allowed (person, 2026-11-29)\n```\n-0] |
| m-in-not-startswith | 1 | KILLED | 3 failed, 36 passed, 725 deselected in 10.77s | test_loop_limit_negative_forms[N2 indented-  Loop limit: round 4 allowed (person, 2026-11-29)\n-0], test_loop_limit_negative_forms[N3b quoted-The person wrote Loop limit: round 4 allowed (person, 2026-11-29) in review.\n-0], test_loop_limit_on_repo_data |
| m-icase-person | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.36s | test_loop_limit_negative_forms[N4 Person-Loop limit: round 4 allowed (Person, 2026-11-29)\n-1] |
| m-no-fromiso | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.57s | test_loop_limit_negative_forms[N9 month 13-Loop limit: round 4 allowed (person, 2026-13-45)\n-1], test_loop_limit_negative_forms[N9b Feb 30-Loop limit: round 4 allowed (person, 2026-02-30)\n-1] |
| m-format-filter | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.68s | test_loop_limit_malformed_line_counts_as_round |
| m-union-to-one | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.42s | test_loop_limit_counts_r_steps_and_unions_agents |
| m-no-exit1 | 1 | KILLED | 17 failed, 22 passed, 725 deselected in 12.32s | test_loop_limit_bad_line_only, test_loop_limit_boundary_3_and_4, test_loop_limit_counts_r_steps_and_unions_agents, test_loop_limit_negative_forms[N1 fenced-```\nLoop limit: round 4 allowed (person, 2026-11-29)\n```\n-0], test_loop_limit_negative_forms[N10 text after-Loop limit: round 4 allowed (person, 2026-11-29) per the card\n-1], test_loop_limit_negative_forms[N11 basic date-Loop limit: round 4 allowed (person, 20261129)\n-1], test_loop_limit_negative_forms[N2 indented-  Loop limit: round 4 allowed (person, 2026-11-29)\n-0], test_loop_limit_negative_forms[N3 comment-<!-- Loop limit: round 4 allowed (person, 2026-11-29) -->\n-0], test_loop_limit_negative_forms[N3b quoted-The person wrote Loop limit: round 4 allowed (person, 2026-11-29) in review.\n-0], test_loop_limit_negative_forms[N4 Person-Loop limit: round 4 allowed (Person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N5 I2-Loop limit: round 4 allowed (I2, 2026-11-29)\n-1], test_loop_limit_negative_forms[N6 no date-Loop limit: round 4 allowed (person)\n-1], test_loop_limit_negative_forms[N7 arabic digit-Loop limit: round \u0664 allowed (person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N8 leading zero-Loop limit: round 04 allowed (person, 2026-11-29)\n-1], test_loop_limit_negative_forms[N9 month 13-Loop limit: round 4 allowed (person, 2026-13-45)\n-1], test_loop_limit_negative_forms[N9b Feb 30-Loop limit: round 4 allowed (person, 2026-02-30)\n-1], test_loop_limit_one_line_per_round |
| m-no-exit1-nc | 0 | SURVIVED | 39 passed, 725 deselected in 10.51s | - |
| m-no-log-refusal | 1 | KILLED | 5 failed, 34 passed, 725 deselected in 11.09s | test_loop_log_i3_covered_by_round_line, test_loop_log_refused_without_line, test_loop_log_unreadable_log_refused, test_loop_log_unreadable_request_refused_at_4_not_at_3, test_loop_log_written_with_line |
| m-log-n-ge-dropped | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 10.14s | test_log_i2_untimed_refused_from_090, test_loop_log_unreadable_request_refused_at_4_not_at_3 |
| m-log-allowed-dropped | 1 | KILLED | 3 failed, 36 passed, 725 deselected in 10.41s | test_log_i2_untimed_refused_from_090, test_loop_log_i3_covered_by_round_line, test_loop_log_written_with_line |
| m-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.67s | test_loop_limit_unreadable_log_not_checked |
| m-log-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.03s | test_loop_log_unreadable_log_refused |
| m-req-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 11.13s | test_loop_limit_unreadable_request_not_checked |
| m-log-req-unreadable-pass | 1 | KILLED | 1 failed, 38 passed, 725 deselected in 10.58s | test_loop_log_unreadable_request_refused_at_4_not_at_3 |
| m-order-before-090 | 1 | KILLED | 2 failed, 37 passed, 725 deselected in 11.36s | test_loop_log_refusal_order_090_first, test_round_unreadable_log_refused |

```
BASE exit 0 | 39 passed, 725 deselected in 11.34s | ENV 1 /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-130-r1-wpahdvf7/pyc-kwq65up9
collected ids per row: 39 (same on every row, BASE included)
ROWS 24 KILLED 22 SURVIVED 2 (m-d-digit-date,m-no-exit1-nc)
```
(The table above is the runner's own table, moved out of the fence; the fence keeps its other lines.) After the run: `cmp` of the four files between the main checkout and the worktree: all OK.

Survivors, both EQUIVALENT with a measured reason:
- m-d-digit-date (`\d` in the date part of LOOP_LINE): a non-ASCII-digit date then matches the regex but `date.fromisoformat` raises (measured: `date.fromisoformat('٢٠٢٦-١١-٢٩')` -> `ValueError Invalid isoformat string` on python3.11 and 3.13; 3.10 is not installed here), so it is a bad line either way. The round number has no such second check, and its `\d` mutant (m-d-digit) is killed by N7/N8.
- m-no-exit1-nc (`or loop_nc` dropped from the exit): `loop_nc` is set only when `_item_lines` reports an unreadable log file, which it gets from `_read`, and `_read` always records that file in `_UNREAD`, so `unreadable` in the same exit expression is already true (F11 still exits 1 under the mutant). Kept for clarity, as 04 asks.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: .claude/commands/run-item.md, scripts/check_pipeline.py, templates/request.md, tests/test_pipeline_check.py; no ccbot/realtest.py, TRIGGER or TRIGGER_DIRS file)

## For the person
- PR #42 review: if you allowed 122's round 4, write (in your own words, not copied from an agent) the line `Loop limit: round 4 allowed (person, <your date>)` in work/122/request.md, and a `Loop limit: round 5 allowed (person, <your date>)` line only if you allow round 5. Until then `check_pipeline.py` prints `LOOP LIMIT: 122 (...)` and exits 1, and `--log I2 122` / `--log I3 122` (round 5) are refused. This item wrote no line for 122.
- .claude/commands/run-item.md and templates/request.md are rule files (RULE_PATHS): their change needs your OK in review.

## Guardrail status (A1 copies to logs/recurring-issues.md on main, item 036)
RI-007: guardrail extended (130): the person's go-ahead for a round past the 3-loop limit is a dated `Loop limit:` line in request.md, reported as LOOP LIMIT (exit 1) and refused by `--log`; 22 of 24 mutants killed, 2 measured EQUIVALENT.
RI-010: the loop-limit duty now has a field and a check (130); no new occurrence.
RI-016: OPEN, unchanged; this build used a scratch runner with a BASE run, same-ids and sha256 checks (124's runner not on HEAD).

## Deviations from plan
1. C6 found one existing fixture that research 3 missed: `test_log_i2_untimed_refused_from_090` writes four `--log I2 990` lines, so its 4th write was refused. Fixed only by adding `Loop limit: round 4 allowed (person, 2026-11-29)` to that fixture's request.md, as C6 says; the rule is unchanged.
2. The `--log` check is a helper `_loop_refusal(agent, item)` called from `write_log` at the place 04 names (after `elif sent:`, before `now = ...`), not inline code. Same logic and messages; it keeps the conjuncts testable by name.
3. The docstring paragraph sits right after "Items in LEGACY are older than this check..." (after the A1 FAIL and I3 FAIL status entries, before INCOMPLETE), not inside the per-item status list, because LOOP LIMIT is a report line, not an item status.
4. Agent order uses the existing `AGENT` dict (R1..I3) instead of a new tuple.
5. Fixture times in `_loop` are staggered by agent (R1 10:0x ... I3 10:5x) and F7 has an I1 line, because an I3 line after I2 with no earlier line makes 090's `LOG BATCH not computable: no line before I2` INCOMPLETE, which would hide F7's exit 0.
6. Some fixtures share one test function (F3-F5, F12/F13, L2/L3, L6/L8); each part has its own assert.
7. Mutants: 24 rows instead of 04's 21 ids. Added m-d-digit-date (date part of the digit rule), m-log-unreadable-pass and m-log-req-unreadable-pass (the `--log` side of m-unreadable-pass / m-req-unreadable-pass, which 04 names once). m-gt4 is placed on `_loop_refusal`'s bound (`n <= LOOP_LIMIT + 1`), since at the report's range `> 4` is the same int test as m-ge5.
8. `test_repo_pipeline_has_no_skipped_items` now also shows `A1 FAIL: 126`, from 126's 07 committed during this build (item 071), besides 04's expected `I3 FAIL: 122` and `LOOP LIMIT: 122`.
9. My first step-0 command wrote its output to the scratchpad root (`.../scratchpad/cp0.txt`), outside my mkdtemp dir; it was moved into the scratch dir before this file was finished. No other agent's dir was touched.
