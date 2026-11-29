# 06 Verification - 121
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-121-r1-o7m7lcr4

Inside the scratch dir are two detached worktrees at the head bac37c6: `wt` for the unmutated full suite and check_pipeline, and `wtmut` for my own mutants and the targeted runs. Each run has its own pyc dir (`pyc-*`). The mutant script is `scripts/mut.py`, and it restores the file with a sha256 check. Only check_handoff, check_pipeline (`--log` and the step 2 run) and commit_step ran in the main checkout, because item 122's I2 is editing code there. No `git stash`. The code diff is `git diff 509fbc5 bac37c6 -- scripts templates tests`. The commits between those two (3f19f62, ffb51f0) change only work/120 and logs.

## I1 audit (plan vs research)
04 follows 03's map step by step. Its Rule trace covers map steps 1-9, OQ1-OQ6, 02 AGAINST 3 and all 6 Missing-inputs rows. Option B is DROPPED with a reason (03 follow-up, not chosen under OQ4). The texts T-117, D-117, U-117, ADDED_USAGE and R-121 are taken from 03 steps 2-4 and 8 by reference ("word for word"). 04 adds four changes, and each one is declared under "WITH CHANGES" with its reason:
- C1 (empty and outside paths): sourced (git patch on lore.kernel.org for the empty pathspec). The outside-path die is marked UNVERIFIED, and I2 is told to measure it first, with a stop rule (LIVE HOLE back to I1). I2 measured exit 128 for both (05).
- C2 (Feasibility pins): this pins 03's own counts (8 of 8 logged uses, 0 refused repo names), as i1 step 1a asks.
- C3 (`_PATHSPEC_ENV` constant plus a table test): a refactor of 03 step 6's inline list in T-120 style, with the reason given in the plan.
- C4 (`_at121`, `_no_env121`): test helpers, so that 03 step 1's rule "do not edit `_at117`" holds.
Extra research 3 and 4 are reasoning, not new rules. None of 03's removed claims (R2-19) appears in 04. Fit check: tooling, templates and tests only. No ccbot/, config/, .claude/ or 001 rule change. Nothing unsourced.

## I2 audit (build vs plan)
I compared `git diff 509fbc5 bac37c6` with 04 line by line:
- scripts/check_pipeline.py: the module usage line equals 03's U-117 (checked by script: `U117 in module doc True`). `ADDED_USAGE` equals 03's text: the two adjacent literals join to it (`True`). `_PATHSPEC_ENV` sits next to `_ADDED_FLAGS` and has the 4 names. `_ADDED_FLAGS` is unchanged. The D-117 sentence is in `added_hits.__doc__` after whitespace is flattened (`True`). `added_report` has the env loop right after the 117 GIT_EXTERNAL_DIFF/GIT_DIFF_OPTS loop, whose text is unchanged. Then comes the pre-check `p.startswith(":") or any(c in p for c in "*?[\\")` with the exact 04 line, and both run before `_git_ok("branch", ...)`. The docstring has `<literal path or directory>...` and the two guards, each marked `(item 121)`. There are no other hunks: `added_k`, `_added_lines`, the ls-tree loop and the ref print are untouched.
- templates/build-plan.md: only L7 changed, and it is the 03 step 2 text (my script: the 750-character string from 03 is found in the template). The old phrase is gone.
- templates/research-handoff.md: one `+` line right after "Re-derive...", before the table header. It equals 03 step 8 (found in the file).
- tests: the 117 constants are updated and no 117 test body changed. The new `# Item 121` block comes after 120's last test and holds the 10 tests from 04 Expected result, with the ids as listed. Bodies match 04. 7a and 7b assert the exact lines that 03's Self-check built. Deviations in 05 (`_glob121`, `R121_TEMPLATE_LINE`, the extra `_raise_git` in the C2 test, and the two-literal ADDED_USAGE) change no behaviour. The C2 one makes the test stricter.
- Rule texts changed in RULE_PATHS (both templates) are listed in 05 "Rule text for your review" for the person's PR review. No 001 rule the person trades by changes, so no 001 text update is needed.
- 05's counts match my re-runs (targeted 73 passed, suite 1 failed / 1204 passed / 1 skipped, census passes, check_handoff PASS).

Connectivity (re-done): `_PATHSPEC_ENV` is read by `added_report` (my mutant I-envnone, loop emptied, fails all 4 env ids) and by `_at121`, `_no_env121` and the table test. The pre-check is reached from `main(["--added", ...])` (I-none fails 7 ids). The helpers are called by the new tests. `R121_TEMPLATE_LINE` is read by its pin test. Every new branch ends in a named line and exit 1. A literal file or directory reaches the unchanged 117 path (7a, C2). The empty and outside paths end at the `git ls-tree failed (exit ` line, exit 1 (C1 passes). No TODO or FIXME is in the added lines.

Grep reasons in 05: the missing-data grep over ccbot/ finds 38 existing hits, and ccbot/ is unchanged (`git diff --stat 509fbc5 bac37c6 -- ccbot/` is empty, which I confirmed). The added-lines grep has no hit. The new checks are string membership tests, not numeric thresholds. The reasons hold.

Data-hole and edge check: the step 5 filter is per-character, so I checked its edges. A trigger as the first character (`*.txt`, `?.txt`, `[ab].txt`, leading `:`) is covered. A trigger in the middle (`a\b.txt`) is covered. A trigger in a later argument (`calls.txt '*.txt'`) is covered. The empty string has no character and goes on to ls-tree, which dies with 128 (C1 `[empty]`). One edge is unpinned: a `:` that is not the leading character. See the RI-012 note below and 07.

RI-012 (text match negative test): the pre-check classifies a path argument by characters. It does not classify an error or a reply, so the item-059 FAIL rule does not apply by its letter. I still ran the in-text form. Mutant I-colon-anywhere (`p.startswith(":")` changed to `":" in p`) **survives**: 73 passed. No test passes a literal path with `:` inside it (e.g. `a:b.txt`). The mutant fails on the safe side: it refuses that path with exit 1 and never gives a wrong k, so I don't count it as a FAIL. It is a near miss for A1 (07 item 1).

## Tests re-run (output)
Full suite, worktree `wt` at bac37c6, PYTHONDONTWRITEBYTECODE=1, own PYTHONPYCACHEPREFIX:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1204 passed, 1 skipped in 241.29s (0:04:01)
```
The one failure: `check_pipeline.py` on the HEAD worktree exits 1 (`assert 1 == 0`). Its summary block at bac37c6 (my own run in `wt`, exit 1):
```
120: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
121: in progress (FULL: next 06)
122: in progress (FULL: next 05)
I3 FAIL: 120
A1 FAIL: none
INCOMPLETE: none
UNTRACKED CHANGE: none
STASH: none
ORPHAN LOG: none
SKIPPED: none
```
My judgement: the only failing item is 120 (its I3 round 1 FAIL at 3f19f62, round 2 in progress). Under item 071, this exit 1 is expected until 120 gets a PASS round. It is not caused by 121: I2's base/build check_pipeline diff was identical, and no line names 121 as anything other than in progress. The skip is `tests/test_calendar.py:110: could not import 'exchange_calendars'` (standing). The output also has `MAIN AHEAD: origin/main has 1 commits not in HEAD`. That is a branch state for the orchestrator, not a 121 change.

A second, unmutated suite run in `wtmut` gave the same result: `1 failed, 1204 passed, 1 skipped in 157.37s (0:02:37)`, same failing test.

Targeted (wtmut, unmutated):
```
$ python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census or research_handoff or repo_paths"
73 passed, 566 deselected in 14.92s
```
Oldest-Python compile (items 027, 032): `tests/test_safety.py::test_every_py_compiles_on_oldest_python` gave `1 passed in 0.21s`. python3.11 is on PATH (/usr/bin/python3.11). python3.10 is not, so the check ran on 3.11 only. It did not skip.

check_handoff (03-handoff.md exists):
```
$ python3 scripts/check_handoff.py 121
sources count (unique URLs in 01-research.md): 9
fact-check rows: 48
totals line: 48 rows -> 38 as-is, 9 fixed, 1 removed
PASS
exit 0
```

My own mutants (wtmut, `scripts/mut.py`, each with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, restored by sha256, `git status --short` clean afterwards), on the same -k selection:
```
== I-colon-anywhere env: True .../pyc/I-colon-anywhere-b8ncqyl6
   73 passed, 566 deselected in 9.60s
   restored: True
== I-none env: True .../pyc/I-none-8h3vj6cm
   FAILED ...test_added_glob_or_magic_path_not_computed[star]
   FAILED ...test_added_glob_or_magic_path_not_computed[qmark]
   FAILED ...test_added_glob_or_magic_path_not_computed[bracket]
   FAILED ...test_added_glob_or_magic_path_not_computed[bslash]
   FAILED ...test_added_glob_or_magic_path_not_computed[top]
   FAILED ...test_added_glob_or_magic_path_not_computed[exclude]
   FAILED ...test_added_glob_after_literal_path_not_computed
   7 failed, 66 passed, 566 deselected in 11.17s
   restored: True
== I-envnone env: True .../pyc/I-envnone-aj5wn4fs
   FAILED ...test_added_pathspec_env_not_computed[GIT_LITERAL_PATHSPECS]
   FAILED ...test_added_pathspec_env_not_computed[GIT_GLOB_PATHSPECS]
   FAILED ...test_added_pathspec_env_not_computed[GIT_NOGLOB_PATHSPECS]
   FAILED ...test_added_pathspec_env_not_computed[GIT_ICASE_PATHSPECS]
   4 failed, 69 passed, 566 deselected in 10.25s
   restored: True
== I-bracket env: True .../pyc/I-bracket-hidepzby
   FAILED ...test_added_glob_or_magic_path_not_computed[bracket]
   1 failed, 72 passed, 566 deselected in 10.22s
   restored: True
```
(`...` is the scratch dir path above, shortened only in this paste. The `FAILED` lines are `tests/test_pipeline_check.py::...`.) I-none, I-envnone and I-bracket match I2's MG-none, the MP-* set and MG-bracket. I-colon-anywhere survives (see I2 audit).

## Real-data effect (diff_reports output, pasted)
not required (scripts/check_pipeline.py, templates/build-plan.md, templates/research-handoff.md, tests/test_pipeline_check.py; no ccbot/realtest.py or TRIGGER/TRIGGER_DIRS file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001 (ESCALATED: the one new filter has measured counts, 0 tracked paths refused and both logged args pass, pinned by `test_repo_paths_have_no_pathspec_trigger` and `test_added_real_path_args_pass_precheck`, both pass in my run), RI-014 (OPEN: no new git call, census passes at 56, pre-checks are pure Python before any git call), RI-002 (GUARDED: every new path ends in `not computed`, exit 1, never k = 0; I-none/I-envnone killed; the I-colon-anywhere survivor errs on the refuse side, no silent value), RI-004/RI-005 (7a/7b expected lines rebuilt from the f-strings and passing), RI-006 (counts here are pytest's printed lines, ids listed, no typed total), RI-008 (oldest-Python compile test passes on 3.11; 3.10 absent), RI-009 (own mkdtemp dir, detached worktrees, no stash, no work/120 or 122 file touched), RI-010 (each changed text has a pin test, killed by I2's MT/MD/MU1/MU2/MR), RI-011 (multi-base code unchanged, T-117 clauses hold on cc/cc2), RI-012 (not error-text classification; in-text mutant run, survivor noted for A1), RI-015 (all mutants with PYTHONDONTWRITEBYTECODE=1 and a fresh pyc prefix, env line printed).

## Pipeline line (step 2)
check_pipeline line: `121: awaiting A1 (FULL)`

## Sent back / sent to Audit
Sent to Audit: work/121/07-audit-task.md.
