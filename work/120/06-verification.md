# 06 Verification - 120
Verdict: FAIL (round 1)
Sent back to: I2
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf

Inside it: one detached worktree `wt` at the head 4ed3a6e (suite, mutants), pyc dirs `pyc-*` (one per run), and my mutant script `scripts/mut.py`. Only check_handoff, check_pipeline and commit_step ran in the main checkout. No `git stash`. I read I2's scratch dir (i2-120-r1-5pg9w2xv) read-only to find the cause of F-1 and wrote nothing there. 4ed3a6e holds only 120's code on top of 01b9389 (`git diff --stat 01b9389 4ed3a6e`: templates/build-plan.md 1 +, tests/test_pipeline_check.py 176 +, plus work/120/05 and one log line; `-- scripts ccbot config .claude` is empty).

## I1 audit (plan vs research)
04 follows 03's Implementation map steps 0-7 and all 8 Missing-inputs rows (Rule trace in 04). The ids, the T-120 text, the helpers and the expected mutant sets are copied from 03. T-120 in 04/tests matches 03 L117 character for character. 04 makes three changes, all declared as "WITH CHANGES" and all sourced:
- C1 (placement after 119's `- Info rows:` line; order, not adjacency). Source: 119/03 step 6, which takes 03's slot. This is a needed fix, not new scope.
- C2 (`GIT_CONFIG_PARAMETERS`, `XDG_CONFIG_HOME`, `GIT_ATTR_NOSYSTEM`). Sources: the git commit 2b64fc89 and gitattributes(5). `GIT_ATTR_NOSYSTEM` is marked UNVERIFIED and is harmless if git does not know it. I2 measured C2 (ii), and it shows the masking is real.
- C3 (the exact line list after `@@`, which closes the vacuous "or is empty" clause). This is derived from 03 S5.
It adds 3 mutants (M-T120b, M-pin, M-id) for the new asserts, under the template's "Compound checks" rule. Nothing is unsourced. The 001 rule text is DROPPED with a reason (no trading rule changes).

## I2 audit (build vs plan)
I compared `git diff 01b9389 4ed3a6e -- templates tests` with 04 line by line.
- `_at120` matches 04 Files 1 with C2: it calls `_at117`, sets GIT_CONFIG_GLOBAL to devnull and NOSYSTEM to 1, deletes COUNT and PARAMETERS, and sets XDG_CONFIG_HOME and GIT_ATTR_NOSYSTEM.
- `_silent_script` and `_diff_without` match 03 steps 1 and 2. `_diff_without` is test-side only, so the census stays 56 (`test_git_call_census` passes).
- The fixtures 3a-3e match: color x2, ext_diff [external] and [attr] (M-attr (a)), noprefix, textconv as a kill (M-tc (a)), and U0 with the C3 exact list `[" x", "", "+(d, e, g) = f(y)"]`.
- `_added_flag_k1` is an extra helper, declared as a Deviation. It holds 03's "Main as (a)" assertion once. I accept it.
- The 4 asserts of `ADDED_FLAG_ROWS` and the table test match 3f.
- `test_added_flag_rule_template_line` asserts g < compound < t < e and no `## ` line between g and t (C1).
- templates/build-plan.md: one `+` line, the last bullet before `## Expected result`. It is rule text and needs the person's OK in PR review.
- 05's Deviation about the before-count (44, not 37) is explained. I re-ran it: 53 after, so +9.

**F-1 (sent to I2): 05's mutant evidence does not show what 05 says it shows.** 05 says "Every mutant failed exactly its expected set ... No extra or missing id". The output pasted under "Mutants (11)" shows something else:
- 9 of the 11 mutants show `44 passed, 566 deselected` with no FAILED line. Those are A-nocolor, A-noext, A-notextconv, A-noprefix, A-U0, A-add, M-T120 and M-T120b.
- M4 shows `1 failed, 43 passed` and fails only the rename test.
- Only M-pin and M-id ran 53 tests.

So those 9 runs did not contain the 120 tests at all. 44 is the count before the build. The cause is in I2's `scripts/mut.py`: it writes each mutant from `orig/<file>` and restores from it, but the worktree's tests/test_pipeline_check.py was the base copy until the first test-file mutant (M-pin, 10th of 11) copied the build version in. The 9 mutants of check_pipeline.py and the template therefore ran against the pre-120 test file. `orig/test_pipeline_check.py` holds the build version (sha e0a548028d97, 2 `Item 120` hits), and I2's saved `mut.txt` equals the paste.

This breaks 04 Tests and checks 4 ("Any extra or missing id is explained in 05 before FIT") and the RI-006 / RI-010 rule that a pasted result must match the claim drawn from it. The code itself is fine. My own run at 4ed3a6e (below) kills all 12 mutants with exactly 03/04's expected sets. 05 as written is not evidence of that.

**Fix for I2 (05 only, no code change):** re-run the 11 mutants in a worktree where both build files are in place before the first mutant (e.g. `git worktree add --detach <new dir> 4ed3a6e` in a new mkdtemp dir). Paste the new output whole. Replace the sentence "Every mutant failed exactly its expected set" with what the new output shows. Add a Deviation note that says the round-1 paste was made against the base test file, and why.

Connectivity (re-done): all 9 new ids are collected and pass (`--collect-only` gives the same 9 ids as 05). `_at120`, `_silent_script` and `_diff_without` are called by the 7 fixture ids. `_added_flag_k1` is called by all 7. `ADDED_FLAG_ROWS` is read by the table test, and `T120_TEMPLATE_LINE` by the template test. The table test resolves every id through `_collected_ids` (I3-id kills it). T-120 has a consumer: I1 reads it, and the pin test pins it. No TODO and no new untracked file. Grep reasons in 05: ccbot/ is unchanged, so the 38 hits are all pre-existing, and the `^\+` grep on tests gives 0. I accept both. Data-hole edges: not applicable (no data window). RI-012 negative text test: not applicable. The `"\x1b" in out` and `startswith("@@")` checks are test-side sanity legs on git output, not code that classifies an error or reply. Simulator/picker rule (062): not applicable.

## Tests re-run (output)
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-al204ccu
$ python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census"     (wt at 4ed3a6e)
53 passed, 566 deselected in 9.42s
$ python3 -m pytest -q -p no:cacheprovider     (wt at 4ed3a6e, whole suite)
1185 passed, 1 skipped in 242.32s (0:04:02)
$ python3 -m pytest -q -p no:cacheprovider tests/test_safety.py -k oldest -rs
1 passed, 8 deselected in 0.21s
```
Oldest-Python compile test: it ran, not skipped (`/usr/bin/python3.11` is on PATH, python3.10 is not).

check_handoff (main checkout, 2026-11-29):
```
$ python3 scripts/check_handoff.py 120
sources count (unique URLs in 01-research.md): 6
fact-check rows: 86
totals line: 86 rows -> 56 as-is, 30 fixed, 0 removed
PASS
exit 0
```

Mutants (my own, `scripts/mut.py` in my scratch dir, worktree `wt` at 4ed3a6e with both build files in place). Each mutant edits one file, runs `-k "test_added_ or census" -rf` with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, then restores the file and checks it by sha256. I3-dup (duplicated `-U0`) is an extra I added for the no-duplicate assert. Whole output:
```
== I3-nocolor (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-22nyy_v8
  FAILED tests/test_pipeline_check.py::test_added_flag_color[color.ui] - Assert...
  FAILED tests/test_pipeline_check.py::test_added_flag_color[color.diff] - Asse...
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  3 failed, 50 passed, 566 deselected in 8.09s
  restored: True ae797c830423
== I3-noext (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-e__ddcx9
  FAILED tests/test_pipeline_check.py::test_added_flag_ext_diff[external] - Ass...
  FAILED tests/test_pipeline_check.py::test_added_flag_ext_diff[attr] - Asserti...
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  3 failed, 50 passed, 566 deselected in 7.54s
  restored: True ae797c830423
== I3-notextconv (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-qrmw1zhj
  FAILED tests/test_pipeline_check.py::test_added_flag_textconv - AssertionErro...
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  2 failed, 51 passed, 566 deselected in 7.62s
  restored: True ae797c830423
== I3-norenames (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-0e0hdasx
  FAILED tests/test_pipeline_check.py::test_added_rename_counts_with_no_renames
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  2 failed, 51 passed, 566 deselected in 7.32s
  restored: True ae797c830423
== I3-noprefix (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-16m7eiz5
  FAILED tests/test_pipeline_check.py::test_added_flag_noprefix - AssertionErro...
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  2 failed, 51 passed, 566 deselected in 8.13s
  restored: True ae797c830423
== I3-U0 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-6vapluhs
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  1 failed, 52 passed, 566 deselected in 7.26s
  restored: True ae797c830423
== I3-add (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-k7c_6g3z
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  1 failed, 52 passed, 566 deselected in 7.35s
  restored: True ae797c830423
== I3-dup (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-0r1225a3
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  1 failed, 52 passed, 566 deselected in 6.90s
  restored: True ae797c830423
== I3-T120del (templates/build-plan.md)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-e8hyyzcd
  FAILED tests/test_pipeline_check.py::test_added_flag_rule_template_line - ass...
  1 failed, 52 passed, 566 deselected in 9.59s
  restored: True a78e62cbcfd1
== I3-T120b (templates/build-plan.md)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-moxg27ek
  FAILED tests/test_pipeline_check.py::test_added_flag_rule_template_line - ass...
  1 failed, 52 passed, 566 deselected in 9.71s
  restored: True a78e62cbcfd1
== I3-pin (tests/test_pipeline_check.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-jo58vyw2
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  1 failed, 52 passed, 566 deselected in 6.72s
  restored: True e0a548028d97
== I3-id (tests/test_pipeline_check.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i3-120-r1-1b8177pf/pyc-7udq36ds
  FAILED tests/test_pipeline_check.py::test_added_flag_table_matches_tuple - As...
  1 failed, 52 passed, 566 deselected in 12.56s
  restored: True e0a548028d97
```
Each failed set equals 03 step 5 / 04 Tests and checks 4 (A-noext with `[attr]`; A-notextconv {table, textconv} because M-tc gave (a)). `git -C wt status --short` after the runs: empty.

BUG guardrail (step 3): the fix is the per-flag fixtures plus the table test, and the prevention guardrail is T-120 in templates/build-plan.md, pinned by `test_added_flag_rule_template_line`. Both are in place. Would they have caught the original error? Yes. The request's evidence was that "removing `--no-color` or `--no-ext-diff` leaves all 37 117 tests passing". At the head, I3-nocolor fails 3 tests and I3-noext fails 3 tests. Every single drop fails at least the table test, and 5 of 6 drops also fail a behaviour fixture. `-U0` is the measured EQUIVALENT. RI-002 restore-a-default probe: no default was removed in this item. The analogue (putting back the pre-120 state, one flag missing, with no test noticing) is the 6 drop mutants above.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 01b9389 4ed3a6e -- . ':!work' ':!logs'`: templates/build-plan.md, tests/test_pipeline_check.py)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-002, RI-004, RI-005, RI-006, RI-007, RI-009, RI-010, RI-012, RI-014, RI-015 (RI-001 ESCALATED: every kill count is measured, and my 12 mutants re-measure them; RI-002 GUARDED, this item's class: 6 of 6 drops are killed at the head, F-1 is about evidence only; RI-004/005: +9 and the C3 list re-derived, 44 to 53 re-run; RI-006/RI-010: F-1, the pasted mutant lines contradict 05's claim; RI-007: Scope FULL, all steps present; RI-009: own mkdtemp dir, worktree inside it, no stash; RI-012: exact set/list equality only, no code classifies text; RI-014 OPEN: full clones only, unchanged; RI-015: fresh pyc prefix per run, env lines pasted)

## Pipeline line (step 2)
check_pipeline line: `120: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` (exit 1, expected in a FAIL round; INCOMPLETE none, LOG TIME/LOG BATCH do not name 120, STASH none)

## Sent back / sent to Audit
Sent back to I2 (F-1): re-run the 11 mutants in a worktree that holds both build files before the first mutant, paste the whole output, correct the "Every mutant failed exactly its expected set" sentence, and add the Deviation note. No code change is asked for. No 07 this round.
