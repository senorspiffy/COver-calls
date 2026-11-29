# 05 Build report - 120
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r1-5pg9w2xv
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r

Round 2 (send-back from 06 F-1, I3 FAIL r1): 05 only, no code change. The 11 mutants and the full suite were re-run in a new worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/wt` (`git worktree add --detach` at 4ed3a6e, which holds both build files). The round-2 mutant output replaces the round-1 paste below, and the round-1 problem is described under Deviations. The main checkout was not used for any test run in round 2. No `git stash`.
Round 2 changes no code file. The build's file count, from the build commit, because the main checkout now also holds item 121's uncommitted edits: `git diff --stat 01b9389 4ed3a6e -- . ':!work' ':!logs' | tail -1` gives ` 2 files changed, 177 insertions(+)`.

Base: 7c96792 (item 119 built). Branch daily-fixes/2026-11-28. git version 2.43.0 (`git --version`).

## Changes made (file: what changed)
- tests/test_pipeline_check.py: new block `# Item 120 (RI-002 near miss): one fixture per _ADDED_FLAGS entry.`, appended after `test_added_docstrings` (found by name; it was the file's last test). Contents: `T120_TEMPLATE_LINE` (T-120 word for word), `_at120` (with 04 C2: also deletes `GIT_CONFIG_PARAMETERS`, sets `XDG_CONFIG_HOME` to a non-existent dir, sets `GIT_ATTR_NOSYSTEM=1`), `_silent_script`, `_diff_without`, `_added_flag_k1` (the shared main assertion; see Deviations), tests `test_added_flag_color[color.ui|color.diff]`, `test_added_flag_ext_diff[external|attr]` (M-attr outcome (a)), `test_added_flag_noprefix`, `test_added_flag_textconv` (M-tc outcome (a): a kill fixture), `test_added_flag_U0_context_config` (C3 exact line list), `ADDED_FLAG_ROWS`, `test_added_flag_table_matches_tuple`, `test_added_flag_rule_template_line` (C1 order, not adjacency).
- templates/build-plan.md: T-120 inserted once, as the last `- ` bullet under `## Guardrail tests`, after 119's `- Info rows:` line and just before `## Expected result` (C1). RULE_PATHS change: needs the person's OK in PR review (PR body section "Rule text for your review (item 120)", see the end of this file).

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
2
$ git diff --stat
 templates/build-plan.md      |   1 +
 tests/test_pipeline_check.py | 176 +++++++++++++++++++++++++++++++++++++++++++
 2 files changed, 177 insertions(+)
$ git diff --stat HEAD -- scripts/ ccbot/ config/ .claude/ | wc -l
0
```

## Connectivity check
- [x] every new function/rule is used: `_at120`, `_silent_script`, `_diff_without`, `_added_flag_k1` are called by the 7 fixture ids; `ADDED_FLAG_ROWS` by the table test; `T120_TEMPLATE_LINE` by the template test; T-120 in templates/build-plan.md is read by I1 when writing 04 and pinned by `test_added_flag_rule_template_line`.
- [x] every input has a source, every output has a consumer: fixtures read only repo-local config set in the test (global/system/XDG/`-c`/system attributes cut off by `_at120`); each test's result is a pytest pass/fail; the table ties each `_ADDED_FLAGS` entry to collected ids.
- [x] every branch ends in a defined result: git missing → `@NO_GIT` skip; hostile setting not taking effect → the sanity leg fails with git's output in the message; silent.sh not runnable → `_silent_script` asserts, or git exits 128 and `why is None` fails (never k = 0 and a pass); EQUIVALENT row without a pin → table assert fails with the flag named; uncollected id → `_unresolved` non-empty.
- [x] no leftover TODOs or unused files: `git status` shows only the 2 changed files; no new file.
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l`): 38 hits, all pre-existing; ccbot/ is unchanged (`git diff --stat HEAD -- ccbot/` empty), so 0 new or changed hits. 014 patterns: no dataclass and no `>`/`<` comparison on possibly-NaN data in the new code (`git diff -U0 tests/ | grep -cE "^\+.*(: float = 0|or 0|else 0|fillna)"` → 0). The new `not any(...)` sanity legs are on git text output, not numbers.

## Step 0 measurements (item 120)
Run by `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r1-5pg9w2xv/scripts/m0.sh` in a throwaway F-ii-shaped repo (bare origin + clone) with `GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1`, `GIT_EXTERNAL_DIFF GIT_DIFF_OPTS GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS` unset, `XDG_CONFIG_HOME=<dir>/no-xdg GIT_ATTR_NOSYSTEM=1`. Each stdout is printed as Python `repr`. Whole output (second run, written to `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r1-5pg9w2xv/m0.txt`; the first run in this session gave the same text apart from commit SHAs):
```
== M-col color.ui always
$ git diff --no-ext-diff --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [five-no-color]
exit 0
'\x1b[1mdiff --git a/calls.txt b/calls.txt\x1b[m\n\x1b[1mindex 4e4efa8..ac62f81 100644\x1b[m\n\x1b[1m--- a/calls.txt\x1b[m\n\x1b[1m+++ b/calls.txt\x1b[m\n\x1b[36m@@ -1,0 +2 @@\x1b[m\n\x1b[32m+\x1b[m\x1b[32m(d, e, g) = f(y)\x1b[m\n'
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-col color.diff always
$ git diff --no-ext-diff --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [five-no-color]
exit 0
'\x1b[1mdiff --git a/calls.txt b/calls.txt\x1b[m\n\x1b[1mindex 4e4efa8..ac62f81 100644\x1b[m\n\x1b[1m--- a/calls.txt\x1b[m\n\x1b[1m+++ b/calls.txt\x1b[m\n\x1b[36m@@ -1,0 +2 @@\x1b[m\n\x1b[32m+\x1b[m\x1b[32m(d, e, g) = f(y)\x1b[m\n'
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-col GIT_CONFIG_PARAMETERS (C2 ii): repo-local color.ui always, env color.ui=never
$ git diff --no-ext-diff --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [five-no-color, GIT_CONFIG_PARAMETERS]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-ext diff.external silent.sh
$ git diff --no-color --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [five-no-ext-diff]
exit 0
''
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 127f7a72a2d938bcacb0468c19cd29ef503adfe3 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-attr calls.txt diff=xd, diff.xd.command silent.sh
$ git diff --no-color --no-textconv --no-renames --default-prefix -U0 27478b4afa37e9a7b2912f3fee9d08b83d04dcf5 origin/fix -- calls.txt   [five-no-ext-diff]
exit 0
''
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 27478b4afa37e9a7b2912f3fee9d08b83d04dcf5 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-tc calls.txt diff=tc, diff.tc.textconv silent.sh
$ git diff --no-color --no-ext-diff --no-renames --default-prefix -U0 27478b4afa37e9a7b2912f3fee9d08b83d04dcf5 origin/fix -- calls.txt   [five-no-textconv]
exit 0
''
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 27478b4afa37e9a7b2912f3fee9d08b83d04dcf5 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-pfx diff.noprefix true
$ git diff --no-color --no-ext-diff --no-textconv --no-renames -U0 27478b4afa37e9a7b2912f3fee9d08b83d04dcf5 origin/fix -- calls.txt   [five-default-prefix]
exit 0
'diff --git calls.txt calls.txt\nindex 4e4efa8..ac62f81 100644\n--- calls.txt\n+++ calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 27478b4afa37e9a7b2912f3fee9d08b83d04dcf5 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 4e4efa8..ac62f81 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,0 +2 @@\n+(d, e, g) = f(y)\n'
== M-U0 base 'x\n\n', fix 'x\n\n(d, e, g) = f(y)\n', diff.context 5, diff.suppressBlankEmpty true
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix 55a7ce1924b8e1de32658b2be286b3449dc0b1e8 origin/fix -- calls.txt   [five-U0]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 07e1a15..898712e 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,2 +1,3 @@\n x\n\n+(d, e, g) = f(y)\n'
after @@: [' x', '', '+(d, e, g) = f(y)']
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix -U0 55a7ce1924b8e1de32658b2be286b3449dc0b1e8 origin/fix -- calls.txt   [six]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 07e1a15..898712e 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -2,0 +3 @@ x\n+(d, e, g) = f(y)\n'
== M-U0 control without suppressBlankEmpty
$ git diff --no-color --no-ext-diff --no-textconv --no-renames --default-prefix 55a7ce1924b8e1de32658b2be286b3449dc0b1e8 origin/fix -- calls.txt   [five-U0-noSBE]
exit 0
'diff --git a/calls.txt b/calls.txt\nindex 07e1a15..898712e 100644\n--- a/calls.txt\n+++ b/calls.txt\n@@ -1,2 +1,3 @@\n x\n \n+(d, e, g) = f(y)\n'
```
Results:
- M-col: ESC present with `--no-color` dropped, for both `color.ui always` and `color.diff always`; six flags give plain text. As expected.
- M-ext: `<five-no-ext-diff>` stdout `''`, exit 0; `<six>` has `+(d, e, g) = f(y)`. As expected.
- M-attr: outcome **(a)**. `--no-ext-diff` blocks the `diff.<drv>.command` route (`<six>` has the `+` line, `<five>` is `''`). No LIVE HOLE. `[attr]` id added.
- M-tc: outcome **(a)**. A textconv runs on a text path in git 2.43.0: `<five-no-textconv>` stdout `''` (both sides convert to empty, no hunk). `test_added_flag_textconv` is a kill fixture; `--no-textconv` is not EQUIVALENT.
- M-pfx: first line `diff --git calls.txt calls.txt`. As expected.
- M-U0: the line list after the first `@@` of `<five-U0>` is `[' x', '', '+(d, e, g) = f(y)']`, exactly 04 C3's list. Control without `diff.suppressBlankEmpty`: the second entry is `' '`, so the setting took effect. Not a Deviation.
- C2 (i) `GIT_ATTR_NOSYSTEM` doc count: `git help git 2>/dev/null | grep -c GIT_ATTR_NOSYSTEM` → `0`. The runner has no git man pages ("This system has been minimized by removing packages and content..."; `/usr/share/doc/git` has only RelNotes, changelog, contrib, copyright and no RelNotes file names it). `strings $(git --exec-path)/git | grep -c '^GIT_ATTR_NOSYSTEM$'` → `1`: the git binary does hold the name. The doc text stays UNVERIFIED here; the line stays (harmless, as 04 research 3 says).
- C2 (ii): with repo-local `color.ui always` and `GIT_CONFIG_PARAMETERS="'color.ui'='never'"` exported, `<five-no-color>` gives plain text (no ESC). So a `git -c` setting in the environment does mask the fixture's repo-local setting, and the `delenv` in `_at120` is needed.

## Test output (pasted, not summarized)
Before the build (base 7c96792, main checkout):
```
$ python3 -m pytest -q tests/test_pipeline_check.py -k "test_added_ or census"
............................................                             [100%]
44 passed, 566 deselected in 20.81s
```
After the build:
```
$ python3 -m pytest -q tests/test_pipeline_check.py -k "test_added_ or census"
53 passed, 566 deselected in 5.71s
$ python3 -m pytest -q --collect-only tests/test_pipeline_check.py -k "test_added_flag" | grep ::
tests/test_pipeline_check.py::test_added_flag_color[color.ui]
tests/test_pipeline_check.py::test_added_flag_color[color.diff]
tests/test_pipeline_check.py::test_added_flag_ext_diff[external]
tests/test_pipeline_check.py::test_added_flag_ext_diff[attr]
tests/test_pipeline_check.py::test_added_flag_noprefix
tests/test_pipeline_check.py::test_added_flag_textconv
tests/test_pipeline_check.py::test_added_flag_U0_context_config
tests/test_pipeline_check.py::test_added_flag_table_matches_tuple
tests/test_pipeline_check.py::test_added_flag_rule_template_line
```
44 → 53, +9 new ids (M-attr (a)), all passing. The "37" in 04/03 S7 is not the count on this branch; see Deviations.

### Mutants (11), round 2, scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/wt` at 4ed3a6e
Run by `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/scripts/mut.py`. This is round 1's script plus a pre-check that runs before the first mutant. The pre-check confirms that all three probed worktree files equal the build copies in `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/orig` (copied from the worktree at 4ed3a6e) by sha256. It confirms the worktree test file has the 7 `def test_added_flag_` functions, and that the unmutated `-k` run gives 53. Each mutant edits one file, runs `python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k "test_added_ or census" -rf` with `PYTHONDONTWRITEBYTECODE=1` and a fresh `PYTHONPYCACHEPREFIX` per mutant (env line `True <pyc dir>`, RI-015), then restores the file from the build copy and checks it by sha256. The mutant edits are the same as in round 1. A-add appends `--minimal` (`git diff --minimal HEAD~1 HEAD --stat` exit 0 on this runner). M-T120b moves T-120 to just above `## Guardrail tests`. M-pin turns the -U0 row into `EQUIVALENT: a context ...`. M-id misspells the noprefix id as `test_added_flag_noprefx`. Whole output (`/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/mut.txt`):
```
pre: scripts/check_pipeline.py wt==orig True ae797c830423
pre: tests/test_pipeline_check.py wt==orig True e0a548028d97
pre: templates/build-plan.md wt==orig True a78e62cbcfd1
pre: def test_added_flag_ count in wt test file: 7
pre: unmutated baseline: 53 passed, 566 deselected in 9.28s
== A-nocolor (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/A-nocolor
  3 failed, 50 passed, 566 deselected in 8.00s
  FAILED test_added_flag_color[color.diff]
  FAILED test_added_flag_color[color.ui]
  FAILED test_added_flag_table_matches_tuple
  restored: True ae797c830423
== A-noext (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/A-noext
  3 failed, 50 passed, 566 deselected in 8.24s
  FAILED test_added_flag_ext_diff[attr]
  FAILED test_added_flag_ext_diff[external]
  FAILED test_added_flag_table_matches_tuple
  restored: True ae797c830423
== A-notextconv (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/A-notextconv
  2 failed, 51 passed, 566 deselected in 8.45s
  FAILED test_added_flag_table_matches_tuple
  FAILED test_added_flag_textconv
  restored: True ae797c830423
== M4 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/M4
  2 failed, 51 passed, 566 deselected in 8.03s
  FAILED test_added_flag_table_matches_tuple
  FAILED test_added_rename_counts_with_no_renames
  restored: True ae797c830423
== A-noprefix (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/A-noprefix
  2 failed, 51 passed, 566 deselected in 8.39s
  FAILED test_added_flag_noprefix
  FAILED test_added_flag_table_matches_tuple
  restored: True ae797c830423
== A-U0 (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/A-U0
  1 failed, 52 passed, 566 deselected in 6.88s
  FAILED test_added_flag_table_matches_tuple
  restored: True ae797c830423
== A-add (scripts/check_pipeline.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/A-add
  1 failed, 52 passed, 566 deselected in 8.01s
  FAILED test_added_flag_table_matches_tuple
  restored: True ae797c830423
== M-T120 (templates/build-plan.md)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/M-T120
  1 failed, 52 passed, 566 deselected in 9.76s
  FAILED test_added_flag_rule_template_line
  restored: True a78e62cbcfd1
== M-T120b (templates/build-plan.md)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/M-T120b
  1 failed, 52 passed, 566 deselected in 9.81s
  FAILED test_added_flag_rule_template_line
  restored: True a78e62cbcfd1
== M-pin (tests/test_pipeline_check.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/M-pin
  1 failed, 52 passed, 566 deselected in 8.15s
  FAILED test_added_flag_table_matches_tuple
  restored: True e0a548028d97
== M-id (tests/test_pipeline_check.py)
  env: True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc/M-id
  1 failed, 52 passed, 566 deselected in 9.35s
  FAILED test_added_flag_table_matches_tuple
  restored: True e0a548028d97
```
Against 04 Tests and checks 4 / 03 step 5, by id:
- A-nocolor: {table, color[color.ui], color[color.diff]}, expected 3 ids, got 3.
- A-noext: {table, ext_diff[external], ext_diff[attr]}, expected 3 ids (M-attr (a)), got 3.
- A-notextconv: {table, textconv}, expected 2 (M-tc (a)), got 2.
- M4: {table, rename_counts_with_no_renames}, expected 2, got 2.
- A-noprefix: {table, noprefix}, expected 2, got 2.
- A-U0: {table}, expected 1, got 1.
- A-add: {table}, expected 1, got 1.
- M-T120 and M-T120b: {rule_template_line} each, expected 1, got 1.
- M-pin and M-id: {table} each, expected 1, got 1.

All 11 mutants are killed, and each one's failed set equals its expected set from 04/03. There is no extra id and no missing id. Every run collected 53 ids (failed + passed = 53), so the item-120 tests were present in every run. After the runs, `git status --short` in the worktree printed nothing, and the sha256 values of the three probed files were `ae797c830423`, `e0a548028d97` and `a78e62cbcfd1`, the build values.

Round 1's paste is withdrawn (see Deviations). It is kept below only as the record of what went wrong:
```
round 1 (invalid, base test file in the worktree for the first 9 mutants):
A-nocolor, A-noext, A-notextconv, A-noprefix, A-U0, A-add, M-T120, M-T120b: 44 passed, 566 deselected
M4: 1 failed, 43 passed (test_added_rename_counts_with_no_renames)
M-pin, M-id: 1 failed, 52 passed (test_added_flag_table_matches_tuple)
```

### No-code check and repo check
```
$ git diff --stat HEAD -- scripts/ ccbot/ config/ .claude/ | wc -l
0
$ python3 scripts/check_pipeline.py   (base worktree at 7c96792 → /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r1-5pg9w2xv/cp_base.txt; main checkout with the build → /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r1-5pg9w2xv/cp_build.txt)
base exit 0
build exit 0
$ diff cp_base.txt cp_build.txt
(no output)
$ grep -nE "120|INCOMPLETE|FAIL" cp_build.txt
120:120: in progress (FULL: next 05)
132:I3 FAIL: none
133:A1 FAIL: none
134:INCOMPLETE: none
```
`test_git_call_census` passes (in the `-k` run above), so the census stays 56.

### Full suite
Round 2, in the scratch worktree `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/wt` at 4ed3a6e. It was not run in the main checkout, where item 121's I2 has uncommitted edits.
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-120-r2-7ljg8s4r/pyc-suite-5se1h6i2
$ python3 -m pytest -q -p no:cacheprovider
........................................................................ [ 84%]
........................................................................ [ 91%]
........................................................................ [ 97%]
..................................                                       [100%]
1185 passed, 1 skipped in 242.35s (0:04:02)
```
Suite: 1185 passed, 1 skipped in 242.35s (0:04:02)

Round 1 (main checkout, before the commit):
```
Suite (round 1): 1185 passed, 1 skipped in 169.50s (0:02:49)
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: templates/build-plan.md, tests/test_pipeline_check.py)

## Deviations from plan
- Before-count: 04 Tests and checks 3 expected 37 for `-k "test_added_ or census"` (03 S7). The measured count on this branch before the build is 44: 30 `test_added_*` ids plus 14 census ids, 7 of them `test_from_site_census_equivalent_problems[...]` from item 118, which was built after 117's count of 37. The delta is +9 as planned (44 → 53). Behaviour is unchanged; only the base number in 03/04 was stale.
- `_added_flag_k1(cp)` is a small helper not named in 04: it holds the "Main" assertion that 03 step 3 gives every fixture ("Main as (a)": why None, k = 1, hits `[("calls.txt", NEW117)]`), written once instead of six times. No other behaviour.
- Round-1 mutant evidence was invalid (06 F-1). Round 1's `mut.py` wrote each mutant from a build copy in `orig/` and restored from that copy. But it never checked that the worktree's files equalled those copies before the first mutant. The worktree's tests/test_pipeline_check.py was still the base version (no item-120 tests) until the first test-file mutant (M-pin, 10th of 11). This is I3's finding in 06 F-1: `orig/test_pipeline_check.py` is the build version, sha e0a548028d97. The round-1 worktree has since been removed, so I cannot re-check how it was set up. M-pin wrote the build test file and then "restored" it to the build copy. So the first 9 mutants ran 44 tests instead of 53. Their `44 passed` lines show that the new tests were absent, and the sentence "Every mutant failed exactly its expected set" did not match the paste. I did not check the passed count against 53 before writing that sentence. Fix in round 2: a fresh mkdtemp dir, a worktree at the build commit 4ed3a6e (both files committed, so no copy step), and a pre-check in `mut.py` that asserts sha equality of all three files with the build copies, the 7 new test functions and an unmutated 53 before the first mutant. The code is unchanged. The round-2 output above is the evidence.
- No other deviation. M-attr (a) and M-tc (a) were both outcomes 03/04 defined; M-U0 matched C3.

## Recurring issues checked
Read logs/recurring-issues.md first. Checked: RI-001 (ESCALATED), RI-014 (OPEN), and the GUARDED entries this item touches (RI-002, 004, 005, 006, 007, 009, 010, 012, 015).
RI-001: ESCALATED, unchanged (every flag's kill count measured on git 2.43.0: 5 behaviour-killed flags, 1 EQUIVALENT (-U0); table kills 6 of 6 drops)
RI-002: GUARDED, held. Near miss "117 guard flags untested (120)" closed: 6 single-flag drops and A-add each fail a named test (mutant run above)
RI-004: GUARDED, held (C3 line list measured, not derived only)
RI-005: GUARDED, held (+9 re-derived: 2 + 2 + 1 + 1 + 1 + 1 + 1)
RI-006: GUARDED, held (counts from pytest's own lines; the stale 37 is recorded as a Deviation, not copied)
RI-007: GUARDED, unchanged (Scope FULL; only tests and one template line)
RI-009: GUARDED, held (own mkdtemp dir, worktree inside it, no git stash; 119's work/ paths untouched)
RI-010: GUARDED, held (T-120 pinned by `test_added_flag_rule_template_line`)
RI-012: GUARDED, held (exact set and list equality only)
RI-014: OPEN, unchanged (full clones only)
RI-015: GUARDED, held (env lines pasted, fresh prefix per mutant and for the round-2 suite)
Round 2 re-check: RI-006 / RI-010 held after the fix (the claim now matches the pasted output id by id, with 53 collected in every run); RI-009 held (new mkdtemp dir i2-120-r2-7ljg8s4r, worktree inside it, round 1's dir and I3's dir not written, no `git stash`, no test run in the main checkout).

## Rule text for your review (item 120)
For the PR body (A1 / orchestrator): T-120 word for word, the last bullet under `## Guardrail tests` in templates/build-plan.md (C1 placement: after the `- Info rows:` line, before `## Expected result`):
```
- Guard flags: <tuple, file:line> → one mutant per entry, each with a fixture that sets the config the flag overrides and a leg showing that config takes effect without the flag, or EQUIVALENT (pinned by <test id>): <reason, from a measured run>; a test asserts the table of entries equals the tuple (item 120)
```
M-attr: (a), `--no-ext-diff` blocks the `diff.<drv>.command` route on git 2.43.0. M-tc: (a), a textconv runs on a text path, so `--no-textconv` is a behaviour kill, not EQUIVALENT. `-U0` EQUIVALENT reason: a context line starts with " " or is empty, never "+" (M-U0, measured with `diff.context 5` and `diff.suppressBlankEmpty true`).

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
