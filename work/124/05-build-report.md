# 05 Build report - 124
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1

Base: branch daily-fixes/2026-11-29, HEAD at build start 6e4ab23 (122's final branch state per 04 C1: `MUTANT_ROWS_FROM = 124`, `mutant_rows_problems`, the 122 block in `incomplete()`, `_mutant_line`). HEAD moved during the build to 799332b (126 I3), then after the build commit to 9c4e3a6 / 43039bb (130 I3, A1); none of those commits touches a file this item changes. Build commit: ab4effa (`ab4effa2e77be221c66ca876605a6ca3b6e8011f`), made with commit_step.py before the mutant runs (04 order step 5). Python 3.13.18 for pytest; python3.11 for py_compile.

Recurring issues checked (item 013), open or ESCALATED first:
- RI-001 (ESCALATED): cutoff `MUTANT_BASE_FROM = 131`: `ls -d work/13*` prints only `work/130` at build time, so 0 of 0 real 05/06 at ID >= 131 and the floor stays 131 (04 Files 3); pinned by `test_mutant_base_cutoff_boundary[FROM|FROM-1]`. Anchor rule count == 1: case (j) gives counts 0 and 2. Fixture selection: case (a) BASE measured `6 ids`, `5 passed, 1 skipped`, as 03's Self-check says; case (b) 8 ids (`1 failed, 6 passed, 0 errors, 1 skipped`); case (v) 5 ids. `SITE_ROWS` recounted at build time: 18 before, 19 after (`test_from_site_census` asserts 19). Case (n)'s 5 s budget (design value): `test_n_row_timeout` took 6.15 s in total with the 5 s row timeout (`--durations` below), so BASE and setup took about 1.2 s and no change was needed.
- RI-014 (OPEN): no new git path in check_pipeline; the new block reuses `_rule_seen` + `unsure`, pinned by SE `mutantbase05/06` in shallow and nogit modes and by `test_mutant_base_no_anchor_env_is_strict`. The runner's git failures are named: `SETUP: git status failed (<rc>)` (f2), `NOT IN COMMIT:` (t), `SETUP: ref ... not found`, `SETUP: worktree add failed: ...`, `SETUP: git ls-tree failed (<rc>)`.
- RI-016 (OPEN, this item): files 1-9 are the guardrail. Case (d) (120's shape: a stale unmutated test file gives `STALE:`, exit 2, no BASE) and case (b) (122's shape: a red id in the selection gives `BASE ERROR (exit 1, ...)`, exit 2, no row) pass; u1 (R3 hash compare removed) is KILLED by (d) and (e) in run A.
- RI-002 (GUARDED): every absent input is a named error, never a pass or a kill (Missing inputs list in 04: (o), (t), (f2), (m), (u), (u2), (c), (c2), (b), (n2), (l), (w); b2, b7, b8; the unreadable / absent / no-anchor tests). See the missing-data grep below.
- RI-006 (GUARDED): no typed totals. Both `Mutant rows:` markers and `Mutant base:` lines are copied from the fenced `ROWS` / `BASE exit 0` lines; file counts come from commands.
- RI-008 (GUARDED): no `file_digest` (case r); `python3.11 -m py_compile` exit 0 below.
- RI-009 (GUARDED): the runner's TemporaryDirectory and worktree are under my scratch dir; `git worktree list | grep -c i2-124` prints 0 after both runs. No `git stash`. Two worktrees left by runs I stopped (see Deviations 1) were removed with `git worktree remove --force` on their own paths only.
- RI-010 (GUARDED): the agent duty (MB_AGENT in i2, i3, a1) is backed by the runner and `mutant_base_problems`, and pinned by `test_mutant_base_agent_texts`.
- RI-012 (GUARDED): runner verdicts come from the exit code and junit only; the env line is compared with `==`; BASE_LINE / MUTANT_BASE_VALUE are fullmatch only, b9 is the negative (u11 `.search` KILLED by b9).
- RI-015 (GUARDED): each pytest run and each module check gets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX inside the runner's TemporaryDirectory, beside `wt/` (C6); `-I` is never used (case r).
- RI-003, RI-004, RI-005, RI-007, RI-011, RI-013 (GUARDED): not touched (no calendar, worked example, hand-off numbers, branch-diff code or realtest output).

RI-016: guardrail built (124); GUARDED when merged and case (d) or (b) fails on main with R3 or R7 removed

## Step 0 (preconditions, after `git fetch origin`)
```
$ python3 scripts/check_pipeline.py   (before any edit; lines other than `NNN: complete` / `LEGACY` shown; exit 1)
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
124: in progress (FULL: next 05)
125: in progress (FULL: next 05)
126: A1 FAIL (FULL; sent back, needs a later A1 PASS line (item 042))
130: in progress (FULL: next 06)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (1 days)
  origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122
A1 FAIL: 126
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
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
```
Rule files this branch and its unmerged base change (run after the build commit, so it includes this build's five rule-file edits):
```
$ git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py
 .claude/agents/a1-auditor.md  |   3 +-
 .claude/agents/i1-reviewer.md |   2 +-
 .claude/agents/i2-builder.md  |   4 +-
 .claude/agents/i3-verifier.md |   2 +-
 .claude/commands/run-item.md  |   4 +-
 scripts/check_pipeline.py     | 524 +++++++++++++++++++++++++++++++++++++++---
 templates/build-plan.md       |   6 +
 templates/build-report.md     |   5 +
 templates/daily-audit.md      |   2 +
 templates/request.md          |   1 +
 templates/research-handoff.md |   1 +
 templates/verification.md     |   4 +
 12 files changed, 522 insertions(+), 36 deletions(-)
```

## Changes made (file: what changed)
- NEW scripts/mutants.py (04 Files 1, 03 R1-R12, C2-C4, C6-C8): module docstring with the usage line, exit codes, "BASE runs once (no flake re-run)", "A kill is a failed id that passed in BASE", "Results come from the exit code and junit only (RI-012)", "One selection per run". `junit_key`, `read_junit`, `JunitError` loaded by path from scripts/probe_guardrails.py (unchanged). `RESERVED` (the 12 words) and `ROW_ID`. Functions `_git`, `_relative_problem`, `_load_rows`, `_probed_files`, `_blob`, `_git_status`, `_child_env`, `_env_line`, `pytest_cmd`, `_run`, `_module_name`, `_module_file`, `_base_verdict`, `_row_verdict`, `_restore`, `_restore_check`, `main`, `_run_all` (main's body inside the worktree `try`). Output lines in R2-R11 order as 04 lists.
- NEW tests/test_mutants.py (04 Files 2): fixture repo (pkg/__init__.py, pkg/mod.py, tests/test_mod.py, test_tab.py, test_red.py, test_slow.py; no pyproject, no .gitignore); cases (a), (b), (c)/(c2), (d), (e), (f), (f2), (g), (h), (i)/(p), (j)/(k), (l), (m) x2, (n), (n2), (o) 16 refusals + 12 reserved ids, (q) x2, (r), (s), (t), (u)/(u2), (v), (w); each asserts every output line (fullmatch) and the exit code. (d), (e), (f), (w) set GIT_CONFIG_GLOBAL to an empty file and GIT_CONFIG_NOSYSTEM=1.
- scripts/check_pipeline.py (04 Files 3): `MUTANT_BASE_FROM = 131`, `MUTANT_BASE_VALUE`, `BASE_LINE` after `TABLE_DELIM` with the 04 comment, exact source; `mutant_base_problems(text, step)` after `mutant_rows_problems` (B1-B6, entry texts from 03); the item-124 block in `incomplete()` right after the 122 block (unreadable → `<step> mutant base not checked (<why>; item 124)`, gate `_rule_seen(..., "MUTANT_BASE_FROM", env)` → `no Mutant base check`, `unsure` → unchecked); module docstring paragraph "Item 124 (RI-016)" after the Item 122 paragraph; `incomplete()` docstring (Item 124 paragraph, "Mutant base (05 and 06, item 124)" in the unchecked list); the 088 call-count sentence gains "13 from MUTANT_BASE_FROM on (05 and 06 MUTANT_BASE_FROM, item 124)" (no test pins that count: `grep -n "11 from" tests/*.py` gives nothing).
- tests/test_pipeline_check.py (04 Files 4): `_mutant_line` returns `Mutant base: none (fixture)` above the rows line from 131 on (C10); `test_unfilled_template_suite_line_is_incomplete` expected string gains the B1 value entry for the template placeholder; `MB_CASES` b1-b17, b17i, b19 (`test_mutant_base_fixtures`, 21 ids incl. b13-swapped, b15-a/b), `test_mutant_base_b18_line_between_marker_and_table`; `test_mutant_base_incomplete_05_06[05|06]`; `test_mutant_base_cutoff_boundary[FROM|FROM-1]`; `test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen|G-seen]`; `test_mutant_base_unreadable_05_not_checked`; `test_mutant_base_absent_step_file_no_entry`; `test_mutant_base_no_anchor_env_is_strict`; template/agent pins `test_mutant_base_template_lines[2]`, `test_mutant_base_template_is_b1_value_entry[2]`, `test_mutant_base_agent_texts[3]`; SE_CASES + `mutantbase05`, `mutantbase06`; `cp.MUTANT_BASE_FROM` in the shallow-elif cutoff loop; SITE_ROWS + `MUTANT_BASE@incomplete`, length assert 18 → 19. C10 fixture edits that were red, each made stricter, never looser: `test_unreadable_06` and `test_unreadable_05_at_suite_check` (expected INCOMPLETE text gains the `mutant base not checked (...; item 124)` entry, C9); `test_mutant_rows_incomplete_05_06[05-b]` (its body gets a good `Mutant base: 24 ids at aaaaaaaaaaaa` line and fenced `BASE exit 0 | 24 ids | ...` line; `_mr_item` drops the fixture's `Mutant base:` line when the body brings its own; the expected entry is unchanged).
- templates/build-report.md, templates/verification.md (04 Files 5, 6, C5): 124's sentence, then the `Mutant base:` placeholder, inserted between 122's sentence and 122's `Mutant rows:` placeholder; verification.md's sentence ends "; 05's BASE line is quoted in prose, never in a fence (item 124)." (RULE_PATHS: needs the person's OK in PR review.)
- .claude/agents/i2-builder.md, i3-verifier.md (right after the 122 sentence ending "when no mutant ran (item 122).") and a1-auditor.md (end of the PYTHONPYCACHEPREFIX paragraph, "(item 107)."): MB_AGENT "Commit the build, then run mutants with `scripts/mutants.py --ref <build sha>` (no hand-written runner); paste its output whole; copy BASE onto `Mutant base:` and ROWS onto `Mutant rows:` (item 124)." (RULE_PATHS.)
- Not touched: scripts/probe_guardrails.py, tests/test_probe_guardrails.py, scripts/conjuncts.py, logs/recurring-issues.md.

File counts. The build was committed before this file was written (04 order step 5), so `git status` now shows 0 for both; the counts are taken from the same commands just before the build commit, and from the build commit itself:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'     (before the build commit)
2
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'     (before the build commit)
7
$ git diff --name-status 799332b ab4effa -- . ':!work' ':!logs' | grep -c '^A'
2
$ git diff --name-status 799332b ab4effa -- . ':!work' ':!logs' | grep -c '^M'
7
$ git diff --stat 799332b ab4effa
 .claude/agents/a1-auditor.md  |   2 +-
 .claude/agents/i2-builder.md  |   2 +-
 .claude/agents/i3-verifier.md |   2 +-
 scripts/check_pipeline.py     |  82 ++++++-
 scripts/mutants.py            | 480 +++++++++++++++++++++++++++++++++++++
 templates/build-report.md     |   2 +
 templates/verification.md     |   2 +
 tests/test_mutants.py         | 535 ++++++++++++++++++++++++++++++++++++++++++
 tests/test_pipeline_check.py  | 249 +++++++++++++++++++-
 9 files changed, 1338 insertions(+), 18 deletions(-)
```
New: 2. Changed: 7. Total 9, as 04 plans.

## Connectivity check
- [x] every new function/rule is used: each mutants.py function is called from `main`/`_run_all` (`_relative_problem` from `_load_rows` and `_probed_files`; `_ids`, `_counts`, `_bad_lines` from the verdict and print code); `main` is the CLI entry and is called by every runner test; `mutant_base_problems` is called by `incomplete()`; MUTANT_BASE_FROM by `incomplete()` (SITE_ROWS row); BASE_LINE / MUTANT_BASE_VALUE by `mutant_base_problems`; BASE_LINE and ROWS_LINE also by test (s), which ties the runner's lines to the check.
- [x] every input has a source, every output has a consumer: inputs `--ref` (git), rows.json, `--paths`, the worktree files and blobs, `git status`, the child env line, junit XML; outputs the runner's stdout lines, pasted whole in 05/06/audit files and read by `mutant_rows_problems` (ROWS) and `mutant_base_problems` (BASE), and the exit code (0/1/2); the check's entries go to INCOMPLETE / RULE NOT SEEN / unchecked.
- [x] every branch ends in a defined result: every R1 refusal is one `SETUP:` line + exit 2; STALE / NOT IN COMMIT / DIRTY / git status failed / ENV ERROR / BASE ERROR exit 2 with no row run; each row ends in KILLED, SURVIVED, IDS CHANGED, ANCHOR MISSING or a named ERROR (incl. `exit 1 with 0 failed`, `exit 0 with <f> failed`, `file is not UTF-8 text`, a row ENV mismatch), then RESTORED or NOT RESTORED + STOPPED (exit 2, no ROWS); otherwise ROWS + exit 0/1. In the check: no marker, bad value, B3-B6 entries, unreadable → not checked, absent file → none, gate not seen → RULE NOT SEEN, shallow → unchecked.
- [x] no leftover TODOs or unused files: `git diff 799332b ab4effa | grep '^+' | grep -c TODO` prints 0; no file outside the nine.

Missing-data policy:
```
$ grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l
38
$ git diff --stat 799332b ab4effa -- ccbot/ | wc -l
0
```
No ccbot/ file changed, so none of the 38 hits is new or changed. The same pattern (plus `: float = ` / `: int = `) on scripts/mutants.py and on the `+` lines of the check_pipeline.py diff gives no hit. No dataclass was added. The `<`/`>` tests are on ints from junit counts (`n["passed"] < 1`) or line counts, never NaN; an absent junit is `None` → `no junit result` / `counts n/a`, never 0.

## Test output (pasted, not summarized)
Runner cases (before the build commit):
```
$ python3 -m pytest -q tests/test_mutants.py tests/test_probe_guardrails.py --durations=5
........................................................................ [ 98%]
.                                                                        [100%]
============================= slowest 5 durations ==============================
6.15s call     tests/test_mutants.py::test_n_row_timeout
3.94s call     tests/test_mutants.py::test_q_module_check
3.18s call     tests/test_mutants.py::test_m_env_per_run
3.12s call     tests/test_mutants.py::test_a_killed_and_survived_exit_0
2.94s call     tests/test_mutants.py::test_s_contract_with_check_pipeline
73 passed in 53.19s
```
Check cases (before the build commit):
```
$ python3 -m pytest -q tests/test_pipeline_check.py
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 805 passed in 75.17s (0:01:15)
```
RI-008:
```
$ python3.11 -m py_compile scripts/mutants.py scripts/check_pipeline.py tests/test_mutants.py tests/test_pipeline_check.py && echo py311 ok
py311 ok
```
Full suite before the build commit:
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1472 passed, 1 skipped in 181.30s (0:03:01)
```
Final full suite (after this file was written, from the repo root):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1472 passed, 1 skipped in 184.39s (0:03:04)
```
Round 1's `Suite:` line (moved into this fence in round 2, item 082):
```
Suite: 1 failed, 1472 passed, 1 skipped in 184.39s (0:03:04)
```

`test_repo_pipeline_has_no_skipped_items` fails on lines of items sent back (`I3 FAIL: 122, 126` at the time of the run; `LOOP LIMIT: 122`, item 071 / 130), which are expected and not a defect of this build, and also on `UNTRACKED CHANGE: ab4effa ...`, which this build caused (Deviations 1).

Real repo after the build (`python3 scripts/check_pipeline.py`, lines other than `NNN: complete` / `LEGACY`; exit 1):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
124: in progress (FULL: next 06)
125: in progress (FULL: next 05)
126: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (1 days)
  origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 126
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 124 (no log line for I2)
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: 124 05-build-report.md (not in HEAD, no I2 log line; a cut-off run? item 077)
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
This run was made after this file was written and before its `--log` line and commit, so it shows `INCOMPLETE: 124 (no log line for I2)` and `UNCOMMITTED STEP: 124 05-build-report.md`; both are this step still in progress. Compared with step 0 there is no other INCOMPLETE entry and no `Mutant base` / `mutant base` text (`grep -c` 0 in both outputs). The other differences come from other items' commits made during this build (126 I3 FAIL in 799332b; 130 I3 PASS and A1 PASS in 9c4e3a6 / 43039bb, so `LOOP LIMIT: 122` and its 130 text stay) and from `UNTRACKED CHANGE: ab4effa ...` (Deviations 1). tests/test_probe_guardrails.py passes (in the 73 above) and `git diff --stat 799332b ab4effa -- scripts/probe_guardrails.py tests/test_probe_guardrails.py` prints nothing.

Mutants. Both runs use the main checkout's `scripts/mutants.py` (equal to ab4effa's) with `--ref ab4effa2e77be221c66ca876605a6ca3b6e8011f --scratch <my scratch dir>`; the runner makes its own detached worktree and its own pyc prefix per run (its `ENV True` lines). The env line for my own commands:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/pyc-zn6h2whu python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/pyc-zn6h2whu
```
BASE runs once per run (no flake re-run). Run A: `--paths tests/test_mutants.py`, rows u1-u10, u23-u29 on scripts/mutants.py. Run B: `--paths tests/test_pipeline_check.py -k mutant_base`, rows u11-u22 on scripts/check_pipeline.py.

Run A:
Mutant base: 56 ids at ab4effa2e77b
Mutant rows: 17

| Id | Mutation (scripts/mutants.py) | Kill case planned (04) | Runner verdict |
|---|---|---|---|
| u1 | R3 `if wt_hex == blob_hex` → `if True` | (d) | KILLED (d, e) |
| u2 | `--untracked-files=all` dropped | (f) | KILLED (f) |
| u3 | BASE `rc != 0 or` dropped from the counts test | (b) | SURVIVED (see Deviations 3) |
| u4 | BASE `passed < 1` test → `if False` | (c2) | KILLED (c2) |
| u5 | row id-set compare → `if False` | (g) | KILLED (g) |
| u6 | K = any failed id (BASE-passed test dropped) | (h) | KILLED (h) |
| u7 | row `rc not in (0, 1)` → `if False` | (i) | KILLED (i) |
| u8 | BASE env `got != expected` → `got not in expected` | (m) | SURVIVED (see Deviations 2) |
| u9 | `_restore_check` re-hash → `if False` | (l) | KILLED (l) |
| u10 | child env keeps PYTEST_ADDOPTS | (m) | KILLED (m) |
| u23 | `-p no:cacheprovider` dropped | (a) | KILLED (r) only (see Deviations 4) |
| u24 | `--porcelain` dropped | (a) | KILLED (a) and 20 more |
| u25 | `--rootdir` dropped | measured | KILLED (r) |
| u26 | row error-count test → `if False` | (p) | KILLED (p) |
| u27 | `-rfE` dropped | measured | KILLED (r) |
| u28 | status re-run after restore removed | (w) | KILLED (w) |
| u29 | one prefix for every run (row mkdtemp removed) | (m) | KILLED (m) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref ab4effa2e77be221c66ca876605a6ca3b6e8011f --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/rows/A.json --paths tests/test_mutants.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u
REF ab4effa2e77be221c66ca876605a6ca3b6e8011f = ab4effa2e77be221c66ca876605a6ca3b6e8011f
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ab4effa2e77b:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == ab4effa2e77b:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == ab4effa2e77b:tests/conftest.py
FILE tests/test_mutants.py sha256 9d2b0239a4c160aa944def4f6c83a7e4b4b994a404e4c58c3c705e08651f40ef == ab4effa2e77b:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-base-cm3olp7c
BASE exit 0 | 56 ids | ab4effa2e77b | 56 passed, 0 skipped
u1 KILLED | 2 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-0-g64cc7s8
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u2 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-1-hfw42cxu
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u3 SURVIVED | 0 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-2-w56vxcof
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u4 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-3-rjn018vo
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u5 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-4-mjr83m5i
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u6 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-5-a8drw8v4
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u7 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-6-sw4dcbw0
    FAILED tests.test_mutants::test_i_p_row_errors[i]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u8 SURVIVED | 0 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-7-18zo13qi
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u9 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-8-m_jhalbc
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u10 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-9-dkhshxrf
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u23 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-10-1utpi5ie
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u24 KILLED | 21 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-11-do5jiflz
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u25 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-12-6r63fzhi
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u26 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-13-qd_o0vds
    FAILED tests.test_mutants::test_i_p_row_errors[p]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u27 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-14-tmztd41g
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u28 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-15-5fkh1cb4
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u29 KILLED | 1 failed of 56 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmpxkky6uus/pyc-16-8jdt5kz0
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 17
(exit 0)
```

Run B:
Mutant base: 38 ids at ab4effa2e77b
Mutant rows: 12

| Id | Mutation (scripts/check_pipeline.py) | Kill case planned (04) | Runner verdict |
|---|---|---|---|
| u11 | `BASE_LINE.fullmatch` → `.search` | b9 | KILLED (b9) |
| u12 | cutoff `>= MUTANT_BASE_FROM` → `>` | 131 boundary | KILLED (boundary FROM) |
| u13 | B1 marker without the "out" state test | b17 | KILLED (b17) |
| u14 | B3 `k_r >= 1 and` dropped | b11 | KILLED (b11) |
| u15 | B4 `k_r == 0 and` dropped | b1 | KILLED (b1 and 9 more) |
| u16 | B4 `and k_b >= 1` dropped | b10 | KILLED (b10 and 6 more) |
| u17 | B5 `nb >= 1 and` dropped | b1 | KILLED (b1 and 6 more) |
| u18 | B5 `and b >= 1` dropped | b10 | KILLED (b10 and 6 more) |
| u19 | B5 `.strip()` dropped | b16 | KILLED (b16) |
| u20 | B6 compares n only | b6 | KILLED (b6) |
| u21 | B6 compares sha only | b5 | KILLED (b5) |
| u22 | B1 early return removed (bad markers dropped, B1 entries kept, B2-B6 run) | b19 | KILLED (b19, b3) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref ab4effa2e77be221c66ca876605a6ca3b6e8011f --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/rows/B.json --paths tests/test_pipeline_check.py -k mutant_base --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u
REF ab4effa2e77be221c66ca876605a6ca3b6e8011f = ab4effa2e77be221c66ca876605a6ca3b6e8011f
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == ab4effa2e77b:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == ab4effa2e77b:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == ab4effa2e77b:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 2c50db0b745a8db81bcaa5700c7d7a6f754e4044becb5ffde485910ac51d065f == ab4effa2e77b:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k mutant_base
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-base-6gw6225v
BASE exit 0 | 38 ids | ab4effa2e77b | 38 passed, 0 skipped
u11 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-0-4t1364m4
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u12 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-1-70syk216
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u13 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-2-g9bi8ww1
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b17]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u14 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-3-434udqns
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b11]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u15 KILLED | 10 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-4-sbui9hzj
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b7]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b8]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u16 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-5-3gz0da7g
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b14]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u17 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-6-kextb8o1
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u18 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-7-v2qc0onz
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b12]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u19 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-8-slgx7lw4
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u20 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-9-vczr8dim
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u21 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-10-7b3il32e
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u22 KILLED | 2 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/tmp907r4l1_/pyc-11-p8apla7n
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b19]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b3]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 12
(exit 0)
```
The rows files are /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r1-hcungi8u/rows/A.json and B.json (made by rows/make_rows.py there, which asserts each anchor occurs once in the file at the build sha). Run A ran 01:27:25-01:40:41 UTC, run B 01:40:41-01:41:37 UTC.

## Test output (round 2, pasted)

### Round 2 build
Base: branch daily-fixes/2026-11-29, HEAD at round 2 build start `7caaa6cddd3571214d63b3c65515ea282d9f2d8e` (7caaa6c, item 125's I2 log commit; 124's code there equals ab4effa / 85cec31, 04 Round 2 Base). Built on the current branch code, not a fresh build (04 R2 Base). Round 2 order (04 R2-1, C12): this `### Round 2 build` part and the 5 files are committed together in one commit with `scripts/commit_step.py` (0 log lines), then mutants run at that commit's sha; their output is added to this section in a later commit with the `--log I2` line. No code-only commit. The heading is `###` inside `## Test output (round 2, pasted)`, not `##`: a `## Round 2 build` outside a read section is an INCOMPLETE entry from ROUND_BUILD_FROM (item 098), and 124 >= 99 (see Round 2 deviations).

Files changed (04 R2 files, 5 edits, nothing new):
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
5
$ git diff --stat
 .claude/agents/a1-auditor.md  |  2 +-
 .claude/agents/i2-builder.md  |  2 +-
 .claude/agents/i3-verifier.md |  2 +-
 tests/test_mutants.py         | 74 +++++++++++++++++++++++++++++++++++++++++++
 tests/test_pipeline_check.py  | 14 +++++---
 5 files changed, 87 insertions(+), 7 deletions(-)
```
- tests/test_mutants.py: (b2) `test_b2_base_exit_1_with_0_failed_stops[exit|hook]`, (b2r) `test_b2r_row_exit_1_with_0_failed_is_error`, (m2) `test_m2_env_line_part_of_expected_stops_before_base[empty|true-only]`, (m2r) `test_m2r_row_env_line_part_of_expected_is_row_error[empty|true-only]` (R2-2, R2-3). Each extra fixture file is added with `monkeypatch.setitem(FILES, ...)` inside its test only.
- tests/test_pipeline_check.py: `MB_AGENT` set to the R2-1 sentence, `MB_AGENT_OLD = "Commit the build, then run mutants"` added, `test_mutant_base_agent_texts` asserts `count(MB_AGENT) == 1` and `count(MB_AGENT_OLD) == 0` (same 3 ids).
- .claude/agents/i2-builder.md, i3-verifier.md, a1-auditor.md: the round 1 MB_AGENT sentence replaced by the R2-1 sentence in the same place. It still ends with "(item 124).", so item 125's sentence (e0cc72c) that follows it in i2-builder.md and i3-verifier.md stays directly after it.
- scripts/mutants.py, scripts/check_pipeline.py, templates: not changed (04 R2 files).

Baseline (round 2 step 1, after `git fetch origin`, at 7caaa6c; `python3 scripts/check_pipeline.py`, lines other than `NNN: complete` / `LEGACY`; exit 1):
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
124: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
125: in progress (FULL: next 06)
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (1 days)
  origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 124
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
`UNTRACKED CHANGE: ab4effa ...` is present before round 2 (round 1's code-only commit). It is the person's decision (an exception or an approved rewrite); round 2 rewrites no history and edits no exception.

Runner and check cases (before the build commit):
```
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_mutants.py
...............................................................          [100%]
63 passed in 50.23s
$ PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k mutant_base_agent
...                                                                      [100%]
3 passed, 803 deselected in 1.00s
$ python3.11 -m py_compile tests/test_mutants.py tests/test_pipeline_check.py && echo py311 ok
py311 ok
```
Full suite before the build commit (from the repo root):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1533 passed, 1 skipped in 185.25s (0:03:05)
```
Final full suite (after this file was written, from the repo root, at 5c81348 + this file):
```
$ python3 -m pytest -q
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1533 passed, 1 skipped in 188.03s (0:03:08)
```
Suite: 1 failed, 1533 passed, 1 skipped in 188.03s (0:03:08)

The one failure lists (in the run before the build commit) `I3 FAIL: 122, 124` and `LOOP LIMIT: 122` (items sent back, expected, item 071) and `UNTRACKED CHANGE: ab4effa ...` (round 1, present before this round). 1533 = 1526 (7caaa6c's I2 125 line) + 7 new runner ids (2 m2, 2 m2r, 2 b2, 1 b2r), as 04 R2 Self-check says.

Mutants, round 2 (04 R2-4), after the build commit `8634ca67766076475da71d376d4b7dc55be39cb5` (8634ca6: the 5 files and this file's `### Round 2 build` part, made with commit_step.py, 0 log lines). Both runs use `scripts/mutants.py` from that commit (unchanged since ab4effa) with `--ref 8634ca67766076475da71d376d4b7dc55be39cb5 --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs`; the runner makes its own detached worktree in a TemporaryDirectory there and its own pyc prefix per run (its `ENV True` lines). Rows files: `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/rows/A.json` (round 1's 17 rows copied from i2-124-r1-hcungi8u/rows/A.json, read only, plus u30 and u31 from 04 R2-2 / R2-3; the build script asserted each of the 19 anchors occurs once in scripts/mutants.py) and `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/rows/B.json` (round 1's B.json, copied unchanged). Tables made from the runner output by `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/mktable.py` (verdict and kill cell from the row and FAILED lines; first 3 ids, then `and N more`). Run A ran 02:54:05-03:11:02 UTC, run B 03:11:02-03:12:04 UTC. The env line for my own commands:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/pyc-evd6ssal python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/pyc-evd6ssal
```

Run A, round 2:
Mutant base: 63 ids at 8634ca677660
Mutant rows: 19

| Id | Mutation (scripts/mutants.py) | Kill case planned (04) | Runner verdict |
|---|---|---|---|
| u1 | R3 `if wt_hex == blob_hex` → `if True` | (d) | KILLED (d, e) |
| u2 | `--untracked-files=all` dropped | (f) | KILLED (f) |
| u3 | BASE `rc != 0 or` dropped from the counts test | (b2) | KILLED (b2 exit, b2 hook) |
| u4 | BASE `passed < 1` test → `if False` | (c2) | KILLED (c2) |
| u5 | row id-set compare → `if False` | (g) | KILLED (g) |
| u6 | K = any failed id (BASE-passed test dropped) | (h) | KILLED (h) |
| u7 | row `rc not in (0, 1)` → `if False` | (i) | KILLED (i) |
| u8 | BASE env `got != expected` → `got not in expected` | (m2) | KILLED (m2 empty, m2 true-only) |
| u9 | `_restore_check` re-hash → `if False` | (l) | KILLED (l) |
| u10 | child env keeps PYTEST_ADDOPTS | (m) | KILLED (m) |
| u23 | `-p no:cacheprovider` dropped | (a) | KILLED (r) |
| u24 | `--porcelain` dropped | (a) | KILLED (a, b2 exit, b2 hook and 24 more) |
| u25 | `--rootdir` dropped | measured | KILLED (r) |
| u26 | row error-count test → `if False` | (p) | KILLED (p) |
| u27 | `-rfE` dropped | measured | KILLED (r) |
| u28 | status re-run after restore removed | (w) | KILLED (w) |
| u29 | one prefix for every run (row mkdtemp removed) | (m) | KILLED (m) |
| u30 | row env `got != expected` → `got not in expected` | (m2r) | KILLED (m2r empty, m2r true-only) |
| u31 | row `if rc == 1:` (exit 1 with 0 failed) → `if False:` | (b2r) | KILLED (b2r) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref 8634ca67766076475da71d376d4b7dc55be39cb5 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/rows/A.json --paths tests/test_mutants.py --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs
REF 8634ca67766076475da71d376d4b7dc55be39cb5 = 8634ca67766076475da71d376d4b7dc55be39cb5
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8634ca677660:pyproject.toml
FILE scripts/mutants.py sha256 80df09b6c7b9e338b4e1f7bb53912005763737589ee55e6dca86a6266b71df94 == 8634ca677660:scripts/mutants.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8634ca677660:tests/conftest.py
FILE tests/test_mutants.py sha256 734fb068fb2fab6c9e293d9d6f50538dc32fc297b32c9c4effcb0e05036c0156 == 8634ca677660:tests/test_mutants.py
CLEAN 0 lines
SELECT tests/test_mutants.py
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-base-4j220jig
BASE exit 0 | 63 ids | 8634ca677660 | 63 passed, 0 skipped
u1 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-0-xmb_tf0y
    FAILED tests.test_mutants::test_d_stale_test_file_stops_before_base
    FAILED tests.test_mutants::test_e_smudge_filter_is_stale
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u2 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-1-u4dj2wec
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u3 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-2-tugpkmxy
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u4 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-3-rk7bzfy8
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u5 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-4-701i4esh
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u6 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-5-ydtnjpe9
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u7 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-6-gn7ondae
    FAILED tests.test_mutants::test_i_p_row_errors[i]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u8 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-7-fkta2bdm
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[empty]
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[true-only]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u9 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-8-ysptt3w1
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u10 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-9-chektmje
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u23 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-10-liypnyz8
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u24 KILLED | 28 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-11-ty7mlqm5
    FAILED tests.test_mutants::test_a_killed_and_survived_exit_0
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[exit]
    FAILED tests.test_mutants::test_b2_base_exit_1_with_0_failed_stops[hook]
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
    FAILED tests.test_mutants::test_b_red_base_stops_before_rows
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c2]
    FAILED tests.test_mutants::test_c_base_selects_nothing_passing[c]
    FAILED tests.test_mutants::test_f_untracked_file_is_dirty
    FAILED tests.test_mutants::test_g_changed_id_set_is_never_killed
    FAILED tests.test_mutants::test_h_failed_id_not_passed_in_base_is_not_a_kill
    FAILED tests.test_mutants::test_i_p_row_errors[i]
    FAILED tests.test_mutants::test_i_p_row_errors[p]
    FAILED tests.test_mutants::test_j_k_rows_that_never_run_pytest
    FAILED tests.test_mutants::test_l_not_restored_stops_the_run
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[empty]
    FAILED tests.test_mutants::test_m2_env_line_part_of_expected_stops_before_base[true-only]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
    FAILED tests.test_mutants::test_m_env_line_mismatch_stops_before_base
    FAILED tests.test_mutants::test_m_env_per_run
    FAILED tests.test_mutants::test_n2_base_timeout
    FAILED tests.test_mutants::test_n_row_timeout
    FAILED tests.test_mutants::test_q_module_check
    FAILED tests.test_mutants::test_s_contract_with_check_pipeline
    FAILED tests.test_mutants::test_u_junit_unreadable[u2]
    FAILED tests.test_mutants::test_u_junit_unreadable[u]
    FAILED tests.test_mutants::test_v_deselect
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u25 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-12-k957jvvv
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u26 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-13-az22sjbr
    FAILED tests.test_mutants::test_i_p_row_errors[p]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u27 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-14-cf8dxltk
    FAILED tests.test_mutants::test_r_source_pins
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u28 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-15-74jp6_7u
    FAILED tests.test_mutants::test_w_untracked_write_is_not_restored
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u29 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-16-j5eqab3f
    FAILED tests.test_mutants::test_m_env_per_run
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u30 KILLED | 2 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-17-xfpn1xtq
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[empty]
    FAILED tests.test_mutants::test_m2r_row_env_line_part_of_expected_is_row_error[true-only]
RESTORED scripts/mutants.py sha256 80df09b6c7b9
u31 KILLED | 1 failed of 63 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmpelm4d5ug/pyc-18-4yw0f01f
    FAILED tests.test_mutants::test_b2r_row_exit_1_with_0_failed_is_error
RESTORED scripts/mutants.py sha256 80df09b6c7b9
ROWS 19
(exit 0)
```

Run B, round 2:
Mutant base: 38 ids at 8634ca677660
Mutant rows: 12

| Id | Mutation (scripts/check_pipeline.py) | Kill case planned (04) | Runner verdict |
|---|---|---|---|
| u11 | `BASE_LINE.fullmatch` → `.search` | b9 | KILLED (b9) |
| u12 | cutoff `>= MUTANT_BASE_FROM` → `>` | 131 boundary | KILLED (boundary FROM) |
| u13 | B1 marker without the "out" state test | b17 | KILLED (b17) |
| u14 | B3 `k_r >= 1 and` dropped | b11 | KILLED (b11) |
| u15 | B4 `k_r == 0 and` dropped | b1 | KILLED (b13-swapped, b13, b15-a and 7 more) |
| u16 | B4 `and k_b >= 1` dropped | b10 | KILLED (boundary FROM, b10, b14 and 4 more) |
| u17 | B5 `nb >= 1 and` dropped | b1 | KILLED (b13-swapped, b13, b15-a and 4 more) |
| u18 | B5 `and b >= 1` dropped | b10 | KILLED (boundary FROM, b10, b12 and 4 more) |
| u19 | B5 `.strip()` dropped | b16 | KILLED (b16) |
| u20 | B6 compares n only | b6 | KILLED (b6) |
| u21 | B6 compares sha only | b5 | KILLED (b5) |
| u22 | B1 early return removed (bad markers dropped, B1 entries kept, B2-B6 run) | b19 | KILLED (b19, b3) |

```
$ PYTHONDONTWRITEBYTECODE=1 python3 scripts/mutants.py --ref 8634ca67766076475da71d376d4b7dc55be39cb5 --rows /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/rows/B.json --paths tests/test_pipeline_check.py -k mutant_base --scratch /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs
REF 8634ca67766076475da71d376d4b7dc55be39cb5 = 8634ca67766076475da71d376d4b7dc55be39cb5
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 8634ca677660:pyproject.toml
FILE scripts/check_pipeline.py sha256 0c17846e06b07a2937d80caf939c5a8fb7a27d1e807987bca4b9f85e5e66ad82 == 8634ca677660:scripts/check_pipeline.py
FILE tests/conftest.py sha256 21f0bde283423d05c6c907ad2edca973f46c3fab3aa153f38f81915aad646f49 == 8634ca677660:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 9a71a42fc20c4448af0ce26e7574b06f572fe58a606df5b98a3f77d4ab870ad2 == 8634ca677660:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k mutant_base
ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-base-rye_qs8t
BASE exit 0 | 38 ids | 8634ca677660 | 38 passed, 0 skipped
u11 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-0-z8e6gjhf
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u12 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-1-gr3rcns2
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u13 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-2-icvo1fzn
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b17]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u14 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-3-bce725e6
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b11]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u15 KILLED | 10 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-4-18z684e0
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b7]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b8]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b9]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u16 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-5-gb3c8nzs
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b14]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u17 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-6-30i9qqal
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13-swapped]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b13]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b15-a]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b1]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u18 KILLED | 7 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-7-oo0gne7u
    FAILED tests.test_pipeline_check::test_mutant_base_cutoff_boundary[FROM]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b10]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b12]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-not-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_gate_follows_rule_file_of_05_commit[G-seen]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[05]
    FAILED tests.test_pipeline_check::test_mutant_base_incomplete_05_06[06]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u19 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-8-5vpkwy6o
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b16]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u20 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-9-w8o8tjue
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b6]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u21 KILLED | 1 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-10-wsyvgrrf
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b5]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
u22 KILLED | 2 failed of 38 ids | ENV True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs/tmp2kdwmbqn/pyc-11-jcyvjxaf
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b19]
    FAILED tests.test_pipeline_check::test_mutant_base_fixtures[b3]
RESTORED scripts/check_pipeline.py sha256 0c17846e06b0
ROWS 12
(exit 0)
```
Run B's verdicts and FAILED ids are identical, row for row, to round 1's run B (`diff` of the row and FAILED lines without the ENV paths: no output). Run A differs from round 1 only by the 7 new ids in each `of N ids` count, by u3 and u8 (SURVIVED in round 1, KILLED now), by the new ids in u24's list and by the new rows u30 and u31. After both runs `git worktree list | grep -c i2-124` prints 0 and `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/runs` is empty.

u3 (06 F-3, F-4): killed by both (b2) shapes, so it is not EQUIVALENT. Round 1's Deviation 3 reasoning (pytest exits 1 only when a test failed) is withdrawn (Deviations 3 now points here). RI-016: (b2) also fails on the build with R7's rc check removed (u3), besides (d) and (b).

Real repo after the mutant runs (04 R2-1 step 8; `git fetch origin`, then `python3 scripts/check_pipeline.py`, lines other than `NNN: complete` / `LEGACY`; exit 1), before this step's `--log` line and commit:
```
122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
124: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))
125: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
STUCK: none
AWAITING A1: none
IN PR: none
OPEN BRANCHES (not merged into HEAD):
  origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-11-29 (1 days)
  origin/daily-fixes/2026-11-26: items none; merges cleanly; last commit 2026-11-29 (1 days)
RULES BRANCH: none
ID CLASH: none
I3 FAIL: 122, 124, 125
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: 124 (05 Suite line does not equal the last I2 log tests field (item 082): '1 failed, 1533 passed, 1 skipped in 185.25s (0:03:05)' vs '1 failed, 1472 passed, 1 skipped in 184.39s (0:03:04)')
RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in 05/06/I2 line; 060: no pytest time in 05/06/I2 line
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or rules changed with no step file of an open work item; a follow-up to a completed item is a new item)
RESEARCH CODE: none
REAL-DATA FIELD: none
UNCOMMITTED STEP: none
STASH: none
ORPHAN LOG: none
UNREADABLE: none
INBOX: none
SKIPPED: none
```
Compared with the baseline: `I3 FAIL:` gains 125 (5c81348, another item) and `INCOMPLETE: 124 (05 Suite line does not equal the last I2 log tests field ...)` is this step in progress (the round 2 `--log` line is written after this file). `UNTRACKED CHANGE:` lists only ab4effa, as before; the build commit 8634ca6 is not listed (it changes work/124/05-build-report.md, a step file of an item open at its parent). The final suite's one failure lists the same lines (`I3 FAIL: 122, 124, 125`, `LOOP LIMIT: 122`, this `INCOMPLETE: 124`, `UNTRACKED CHANGE: ab4effa ...`): items sent back (expected, item 071), this step in progress, and round 1's entry left for the person; none is a defect of this build.

Connectivity (round 2): each new case is collected in run A's BASE (63 ids = 56 + 7) and is the kill of a planned row (u3 by b2, u8 by m2, u30 by m2r, u31 by b2r); `MB_AGENT_OLD` is read by `test_mutant_base_agent_texts`; the new agent sentence is the text that test pins (3 ids, 38 in run B unchanged). Every new branch ends in a defined result: an env line that is part of the expected text is `ENV ERROR (got '<v>')`, exit 2 (BASE) or `<id> ERROR (ENV ERROR (got '<v>')) | pytest not run`, exit 1 (row); exit 1 with 0 failed is `BASE ERROR (exit 1, 0 failed, ...)`, exit 2, or `<id> ERROR (exit 1 with 0 failed)`, exit 1. No TODO, no new file. The text after 124's sentence is unchanged: in i2-builder.md it is item 125's `For each Compound checks target in 04, ...`; in i3-verifier.md it is item 122's `In 06 the marker counts I3's own runner only; ...`, which 125's sentence follows as before (`git diff e0cc72c 8634ca6` of both files changes only the one line holding the 124 sentence, and only that sentence). Compound checks (item 125's conjuncts.py): not applicable in round 2; 124's Compound checks are 04's hand list (125 was built after 124's plan) and round 2 changes no compound check in code.

Missing-data grep (round 2): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` prints 38, the same as round 1; `git diff --stat HEAD -- ccbot/` is empty, so no hit is new or changed. No dataclass and no `>`/`<` test was added (round 2 changes only tests and agent text).

Recurring issues checked (round 2, logs/recurring-issues.md read first): RI-001 (ESCALATED: no new filter; 63 ids / 19 rows and 38 / 12 copied from the fenced BASE/ROWS lines; `MUTANT_BASE_FROM = 131` unchanged, `ls -d work/13*` prints only work/130), RI-014 (OPEN: no new git path), RI-016 (OPEN, this item: (b2), (b2r) close the exit-1-with-0-failed hole; u3, u31 KILLED), RI-002 (empty env value is an error at BASE and per row: (m2), (m2r); u8, u30 KILLED; see Deviations R2-a for a nameless junit testcase counted as passed), RI-007 (the build commit 8634ca6 holds 05; check_pipeline after it lists only the old `UNTRACKED CHANGE: ab4effa ...`), RI-010 (agent sentence pinned once / old text 0 times), RI-012 ((m2)/(m2r) are the part-of-text negatives), RI-006 (counts from commands and runner lines), RI-015 (ENV lines on every run, my own line above), RI-009 (own mkdtemp dir, runner worktree inside it, no stash, nothing run in another agent's dir; round 1's dir read only), RI-008 (python3.11 py_compile of both test files: ok), RI-003, RI-004, RI-005, RI-011, RI-013 (not touched).

RI-016 status for A1 (unchanged line above): guardrail built (124); round 2 adds (b2) and (b2r) for the exit-1-with-0-failed shape.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 799332b ab4effa`: .claude/agents/a1-auditor.md, i2-builder.md, i3-verifier.md, scripts/check_pipeline.py, scripts/mutants.py, templates/build-report.md, templates/verification.md, tests/test_mutants.py, tests/test_pipeline_check.py; no TRIGGER file)

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

1. FINDING for I1 / the person: the build commit ab4effa carries no step file of an open item, so check_pipeline now prints `UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md ... tests/test_pipeline_check.py (item 053: ...)` and exits 1 on it, and `test_repo_pipeline_has_no_skipped_items` fails on that line too. Cause: 04's order (step 5 "Commit the build", step 6 run mutants at that sha, 05 written after) against run-item's "I2 commits each code change together with its 05 change" and item 053's per-commit rule (`untracked_changes`: a commit that changes code with no work/<ID>/ step file of an item open at its parent). I noticed it after the first mutant start, stopped those runs (and removed the two worktrees they left), and tried to remake the commit with a first draft of this 05 on the same parent (`git update-ref HEAD 799332b ab4effa`); the permission system refused that history rewrite, so nothing was rewritten and the runs were made again at ab4effa. The same order is now in MB_AGENT ("Commit the build, then run mutants ..."), so every later item that follows it hits the same entry unless the build commit carries a first 05 (suggested wording for I1: "Commit the build together with a first 05, then run mutants ..."). How to clear ab4effa's entry (an exception, or a history rewrite before the PR) is the person's call.
2. u8 SURVIVED (measured; not re-labelled). 04 maps u8 (env `==` → `in`) to case (m), but (m)'s mismatch value `False None` is not a substring of `True <prefix>`, so `got not in f"True {prefix}"` still prints ENV ERROR. A kill needs a child line that is a strict part of the expected one (for example `True` or the empty string). I added no test (not in the plan); I1 to decide.
3. u3 SURVIVED (measured). `_base_verdict` tests `rc != 0 or failed != 0 or errors != 0` in one condition, so with `rc != 0` dropped, case (b) (rc 1 with 1 failed) still gives the same `BASE ERROR (exit 1, ...)` text. 04 expected (b) to kill it. (Round 2: the reasoning that stood here was refuted by I3's measurement, 06 F-3; u3 is killable and is now killed by (b2), see Round 2 build.)
4. u23 is KILLED by (r) only, not by (a) as 04 says: with the cache plugin on, pytest writes `.pytest_cache/.gitignore` (`*`), so `git status --porcelain --untracked-files=all` stays empty. The exact-list assert in (r) kills it, the way 04 names (r) for u25/u27.
5. Texts and choices 04 leaves open, each a defined result: `SETUP: rows file <p> unreadable (<err>)`, `... is not a JSON list`, `row <n> is not a JSON object`, `row <n> lacks <keys>`, `row <n> key <k> is not a string`, `row id '<id>' is not [A-Za-z][A-Za-z0-9_.-]*` / `is reserved` / `is used twice`, `SETUP: no --paths`, `SETUP: scratch <dir> is inside the repo`, `SETUP: git ls-tree failed (<rc>)`; a row whose file is not UTF-8 → `ERROR (file is not UTF-8 text) | pytest not run`; a row env mismatch → `ERROR (ENV ERROR (got '<text>')) | pytest not run` (checked before the write, so nothing to restore); `ERROR (exit 1 with 0 failed)` and `ERROR (exit 0 with <f> failed)` for exit/junit combinations pytest should not produce; `counts n/a` in a row line with no junit; a probed file missing from the worktree prints `sha256 none` in STALE / NOT RESTORED. C4's module rule needs at least one package directory: a root-level `.py` gets no module check (`test_q_module_name_rule`). The runner does not print BASE seconds (04's exact BASE line has none); the time is from `--durations` above. B5 is written as "none entry, else count entry", so b14 gives the one none entry 03 lists; B6 runs only when neither B5 entry fires; B6's `line <L>` is the `_md_lines` row number (HTML comments dropped first), as the docstring says. Extra tests beyond 04's list: `test_reserved_tuple_is_the_planned_one`, `test_q_module_name_rule`, and (o) params `notobject` and `pathdot`.
6. Known gap (follow-up, not built): R3's probed files are the row files, the `--paths` files and tracked conftest.py / pyproject.toml (03 Q4). Modules the selected tests load by path (run A: scripts/probe_guardrails.py, scripts/check_pipeline.py) are not hashed. The worktree is a fresh checkout of the sha, so only a hook or filter could make them stale.
7. The `-k mutant_base` selection of run B does not include the SE ids `mutantbase05/06` (no underscore); u12's kill comes from the boundary test as 04 plans.

Round 2 deviations (each measured):
- R2-a. (b2) exit shape: 04 expected `BASE ERROR (exit 1, 0 failed, 1 passed, 0 errors, 0 skipped)`; measured `2 passed` (pytest 9.1.1). The junit holds `<testcase classname="test_exit" name="test_ok" .../>` and a nameless `<testcase time="0.000" />` for the aborted test_zz (measured in `/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-124-r2-f0c0pqw1/exitprobe`: `rc=1`, `errors="0" failures="0" skipped="0" tests="1"`), and `read_junit` (scripts/probe_guardrails.py) counts that element as a passed id `('', '')`. 04 R2-3 allows the measured line; the assertion uses it, with `exit 1, 0 failed` and no `BASE exit 0` line kept. FINDING for I1/I3 (not built, out of this plan): a nameless testcase read as a passed id is an RI-002 shape in `read_junit`; here it cannot pass because rc is 1, but a follow-up could make `read_junit` refuse a testcase with no name.
- R2-b. (b2r) head: 04 says "the 4-file head"; measured 3 files (`tests/conftest.py`, `tests/test_mod.py`, `tests/test_tab.py`), because the only row is on tests/conftest.py, so pkg/mod.py is not a probed file (R3: row files, `--paths` files, tracked conftest.py / pyproject.toml). The runner is unchanged; the expectation uses the measured head.
- R2-c. The build-round heading is `### Round 2 build` inside `## Test output (round 2, pasted)`, not a level-2 `## Round 2 build`: from ROUND_BUILD_FROM (99) a ROUND_BUILD_HEADING outside a read section is an INCOMPLETE entry (item 098), and only a `#{1,2} ` heading closes a read section. check_pipeline after the build commit printed no heading entry.
- R2-d. HEAD moved during the mutant runs to 5c81348 (125 I3 FAIL, another item); it touches no file of this item.
- R2-e. 06's leftover `UNTRACKED CHANGE: ab4effa ...` is unchanged by round 2 and stays for the person (an exception or an approved rewrite). No history rewrite and no exception edit were tried.
