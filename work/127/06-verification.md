# 06 Verification - 127
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5

Build commit 217bdf5 on daily-fixes/2026-11-29. All runs are in my own worktree `wt` (`git worktree add --detach` at 217bdf5) inside the scratch dir; its two build files' sha256 equal `git show 217bdf5:<file>` (a0cf104f... scripts/check_pipeline.py, 1268a653... tests/test_pipeline_check.py). No `git stash`, no checkout switch; item 129's files in the main checkout not touched. `git status --porcelain` in `wt` after the mutant run: empty.

## I1 audit (plan vs research)
- Every 03 map step (1-5), OQ1-OQ6 and the three Missing-inputs rows has a Rule trace line in 04; OQ6 is DROPPED with 03's own reason (out of scope). No 03 step is lost.
- Files 1 / 2a-2d give 03 steps 2-4 word for word (docstring text, `A127`, ids, the step 3 and step 4 docstrings, the new test body). I compared each string with 03's map: same.
- One addition beyond 03: C1 (AST walk asserting every `(item N)` printed by `added_report` is in {117, 121}, at least 8 matches). It is marked as I1's change (FIT WITH CHANGES), and its reason is sourced: 03's R-121 Self-check rule (a clause no fixture speaks about gets one) and I1's own count (Extra research 2: 9 sites, set {117, 121}; L2065 explains 9 vs 03's 8). It has its own mutant (MNEW). Not unsourced.
- Extra research 1 (explicit ids needed) cites the pytest docs; 3 (C1 reads the source, not `__doc__`) and 4 (`setenv(var, "")`) are checked by the build (BASE `[empty]` pass).
- MG-dir: 04 lists its expected kills as `[scripts]`, `[tests]`; the run also fails `test_added_directory_path_counts` and `empty_or_outside[empty]`. 05 explains these as 121's recorded extra kills. Minor plan wording gap, not a defect (a superset of the plan, from 121's code).
- No 001 rule text changes; process tooling only (no ccbot/, config/).

## I2 audit (build vs plan)
`git diff 217bdf5^ 217bdf5 -- scripts tests`, line by line against 04:
- scripts/check_pipeline.py: one docstring line, "(item 117)` line" -> "(item 117 or 121)` line" (Files 1). No executable line changed.
- tests: `A127` after `U117` (2a, allowed place); `test_added_docstrings` gets the A127 assert, the C1 walk and 04's docstring (2b); the `len(func) == 1` guard is an extra assert noted in 05 Deviations (it makes a renamed function fail, not crash; no behaviour change); real-path parametrize with `ids=["scripts", "tests", "colon-inside"]` and 03's docstring (2c); new `test_added_pathspec_env_any_value_not_computed` right after the table test under the `# Item 127` comment, body and docstring as 03 step 4 (2d).
- 05's claims re-checked: diff --stat names only the 2 code files (plus 05 and its log line); `grep -c "(item 117)\` line"` = 0 in the build; census passes in my selection run (BASE 76 passed).
- Connectivity re-done: `A127` is read by `test_added_docstrings`; the C1 walk reads scripts/check_pipeline.py from `REPO` (the worktree's own file, so mutants of it are seen: MNEW and MITEM-env fail it); the 3 new ids are collected (76 = 73 + 3; 05's pre-build 73 from pytest). No new function in code, so no unused code. No TODO/FIXME added.
- Grep reasons in 05: the missing-data grep over ccbot/ (38 existing hits, ccbot/ unchanged) and the added-lines grep (exit 1, no hit) are right for a scripts/tests-only change. I re-ran the added-lines grep: exit 1.
- Measurements re-done (main checkout, git 2.43.0): `git ls-files | grep -c ':'` = 0; `env | grep -c PATHSPECS` = 0; `git ls-files -- ':(top)scripts' | wc -l` unset 7, `=0` 7, `=` 7, `=1` 0. Same as 05, so the step 4 docstring clause "which git itself reads as off" holds on this git. Data-hole edges: n/a (no data window).
- RI-012 negative test (item 059): the pre-check is a text match on the path; `[colon-inside]` (`a:b.txt`, the `:` inside the string) is the in-text negative and it kills I-colon-anywhere and colon-p1. The env loop does not match text (presence test); its `0`/`""` ids pin "any value". Present, so no FAIL on this rule.
- Item 062 (simulator picker rule): n/a, no simulator or replay.
- Not a BUG item (EFFICIENCY), so step 3's fix-plus-guardrail and RI-002 default-restore checks do not apply; no `else 0`-type default was removed.

## Tests re-run (output)
`python3 scripts/check_handoff.py 127` (main checkout):
```
sources count (unique URLs in 01-research.md): 6
fact-check rows: 51
totals line: 51 rows -> 46 as-is, 4 fixed, 1 removed
PASS
exit 0
```
Full suite in `wt` at 217bdf5 (`PYTHONDONTWRITEBYTECODE=1`, fresh `PYTHONPYCACHEPREFIX`, `-p no:cacheprovider`), tail:
```
tests/test_pipeline_check.py:245: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1289 passed, 1 skipped in 210.24s (0:03:30)
exit 1
```
The one failure is `test_repo_pipeline_has_no_skipped_items`; its only failing lines in the captured output are `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122` (`INCOMPLETE: none`, `SKIPPED: none`). Expected under item 071, not caused by 127. Same counts as 05 (1 failed, 1289 passed, 1 skipped).

Oldest Python (items 027, 032): python3.10 is not on PATH, python3.11 is (`/usr/bin/python3.11`). `tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran and passed with 3.11 (`1 passed, 8 deselected`), not skipped. No 3.10 compile was possible here.

My mutant runner (`/tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/runner/mut.py`, run as `python3 -I mut.py <wt> /home/claude/cover-calls 217bdf5`, written by me, not 05's): checks sha256 of both build files against `git show 217bdf5:<file>` before any row (RI-016), BASE must exit 0 with no failure, each anchor must occur exactly once, `--collect-only` ids must equal BASE's, kills count only BASE-passing ids, file restored and re-hashed after each row; `PYTHONDONTWRITEBYTECODE=1` plus a fresh `PYTHONPYCACHEPREFIX` per run and the `True <pyc dir>` line (RI-015). Selection `-k "test_added_ or census or research_handoff or repo_paths"` (04). My first attempt stopped on its own anchor-count assert for MNEW (anchor matched 3 sites, the same runner bug 05 reports); I lengthened the anchor and re-ran every row. Rows beyond 05's 11: A-strip (`os.environ.get(var, "").strip()`, expected `[empty]`) and MITEM-env (env print `(item 121)` -> `(item 122)`, an info row showing C1 catches a new item number on a real site). 05's own runner line reads ROWS 11 OK 11 DEVIATION 0; mine:
```
files: worktree = 217bdf5 for scripts/check_pipeline.py, tests/test_pipeline_check.py (sha256)
== BASE (unmutated build)
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/BASE-slqkhzah
  exit 0; collected 76; 76 passed, 648 deselected in 8.17s
== MDOC
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/MDOC-gw0zv5pv
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 9.10s
    FAILED test_added_docstrings
  OK; restored: True
== MNEW
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/MNEW-jn7zg0i2
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.75s
    FAILED test_added_docstrings
  OK; restored: True
== I-colon-anywhere
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/I-colon-anywhere-4x2qv2d3
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.33s
    FAILED test_added_real_path_args_pass_precheck[colon-inside]
  OK; restored: True
== colon-p1
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/colon-p1-zzgdup31
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.59s
    FAILED test_added_real_path_args_pass_precheck[colon-inside]
  OK; restored: True
== A-truthy
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/A-truthy-yadu4p8l
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 9.14s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
  OK; restored: True
== A-nonempty
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/A-nonempty-8ahq0itn
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 9.00s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
  OK; restored: True
== A-notzero
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/A-notzero-r01m8ixi
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 12.70s
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
  OK; restored: True
== A-gitbool
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/A-gitbool-u2_g711t
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 9.26s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
  OK; restored: True
== A-strip
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/A-strip-bbkzahrm
  exit 1; collected 76 (= BASE); 1 failed, 75 passed, 648 deselected in 8.77s
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
  OK; restored: True
== MG-colon
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/MG-colon-65a3nyc2
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 9.27s
    FAILED test_added_glob_or_magic_path_not_computed[exclude]
    FAILED test_added_glob_or_magic_path_not_computed[top]
  OK; restored: True
== MG-dir
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/MG-dir-culz6i2d
  exit 1; collected 76 (= BASE); 4 failed, 72 passed, 648 deselected in 9.20s
    FAILED test_added_directory_path_counts
    FAILED test_added_empty_or_outside_path_not_computed[empty]
    FAILED test_added_real_path_args_pass_precheck[scripts]
    FAILED test_added_real_path_args_pass_precheck[tests]
  OK (info: no expected set); restored: True
== MP-icase
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/MP-icase-mmtvwwvx
  exit 1; collected 76 (= BASE); 2 failed, 74 passed, 648 deselected in 8.74s
    FAILED test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]
    FAILED test_added_pathspec_env_table_matches_tuple
  OK; restored: True
== MITEM-env
  env: True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-127-r1-drch29g5/pyc/MITEM-env-6br3dmgx
  exit 1; collected 76 (= BASE); 7 failed, 69 passed, 648 deselected in 10.14s
    FAILED test_added_docstrings
    FAILED test_added_pathspec_env_any_value_not_computed[empty]
    FAILED test_added_pathspec_env_any_value_not_computed[zero]
    FAILED test_added_pathspec_env_not_computed[GIT_GLOB_PATHSPECS]
    FAILED test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]
    FAILED test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS]
    FAILED test_added_pathspec_env_not_computed[GIT_NOGLOB_PATHSPECS]
  OK (info: no expected set); restored: True
ROWS 13 OK 13 DEVIATION 0
runner exit 0
```
Mutant rows: 13

| Mutant | Edit (scripts/check_pipeline.py) | Expected (04, or mine) | Failed vs BASE | Result |
|---|---|---|---|---|
| MDOC | docstring back to "(item 117)` line" | `test_added_docstrings` | `test_added_docstrings` | killed |
| MNEW | new guard `if paths == ["\0"]:` printing `(item 130)` before the branch read | `test_added_docstrings` | `test_added_docstrings` | killed |
| I-colon-anywhere | `p.startswith(":")` -> `":" in p` | `[colon-inside]` | `[colon-inside]` | killed |
| colon-p1 | `or ":" in p[1:]` added | `[colon-inside]` | `[colon-inside]` | killed |
| A-truthy | env test -> `os.environ.get(var) not in (None, "", "0")` | `[zero]`, `[empty]` | `[zero]`, `[empty]` | killed |
| A-nonempty | env test -> `os.environ.get(var)` | `[empty]` | `[empty]` | killed |
| A-notzero | env test -> `os.environ.get(var) not in (None, "0")` | `[zero]` | `[zero]` | killed |
| A-gitbool | env test -> git true words only | `[zero]`, `[empty]` | `[zero]`, `[empty]` | killed |
| A-strip | env test -> `os.environ.get(var, "").strip()` (mine) | `[empty]` | `[empty]` | killed |
| MG-colon | `p.startswith(":") or ` dropped | glob_or_magic `[top]`, `[exclude]` | same 2 | killed |
| MG-dir | `or "." not in p` added | `[scripts]`, `[tests]` (04); 121's 2 extra | 4 (05's same 4) | killed |
| MP-icase | `GIT_ICASE_PATHSPECS` dropped from `_PATHSPEC_ENV` | `env_not_computed[GIT_ICASE_PATHSPECS]`, table test | same 2 | killed |
| MITEM-env | env-loop print `(item 121)` -> `(item 122)` (mine, info) | `test_added_docstrings` among others | `test_added_docstrings` + 6 exact-output ids | killed |

Every row killed; no survivor. A1's E-1 survivor (I-colon-anywhere) and E-2 survivor (A-truthy) are killed by named tests, which is the request's "Done looks like".

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 217bdf5^ 217bdf5`: logs/implementation/2026-11-29.md, scripts/check_pipeline.py, tests/test_pipeline_check.py, work/127/05-build-report.md; no ccbot/realtest.py or TRIGGER/TRIGGER_DIRS file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-002, RI-008, RI-009, RI-012, RI-014, RI-015, RI-016 (RI-001 ESCALATED: every count the build relies on was re-measured by me, not copied: 0 tracked `:` names, 0 PATHSPECS in env, ls-files 7/7/7/0, 76 collected ids, C1's floor of 8 vs the 9 sites 05 measured (MNEW and MITEM-env show the walk sees real sites); RI-002 GUARDED: no default added, `0`/`""` fail closed with a named line; RI-008: oldest-python test ran with 3.11, 3.10 not on PATH; RI-009: own mkdtemp dir, worktree inside it, no stash; RI-012 GUARDED: `[colon-inside]` is the in-text negative and kills both colon mutants; RI-014 OPEN: new ids stub git, C1 reads a file, no new git call, census passes; RI-015 GUARDED: `True <pyc dir>` line on BASE and all 13 rows; RI-016 OPEN: my runner checks sha256 against `git show 217bdf5`, BASE exit 0, same 76 ids per row. RI-003, RI-004, RI-005, RI-006, RI-007, RI-010, RI-011, RI-013: checked, not touched by this item.)

## Pipeline line (step 2)
check_pipeline line: `127: awaiting A1 (FULL)`

## Sent back / sent to Audit
PASS, round 1. Sent to Audit: work/127/07-audit-task.md.
