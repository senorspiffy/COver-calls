# 05 Build report - 123
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-123-r1-g6i639k0

Worktrees used, both inside that dir and removed after use (`git worktree remove`): `base` (detached at caf8b24, base suite) and `mut` (detached at caf8b24 plus one scratch-only commit 64b592d holding the two built files, mutants). `git stash` was not run; `git stash list | wc -l` printed 0. The pyc dir for the mutant runs is `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-123-r1-g6i639k0/pyc-a5xhzlf2`, made by mkdtemp with prefix `pyc-` inside the scratch dir.

## Changes made (file: what changed)
- `.claude/agents/i2-builder.md`: step 4 only. I found the passage by its text (from "Take every file count from a command, never by hand (012): new = " through "(`M `, `A `, `MM`, `AM`) (item 118)."), asserted it occurs exactly once, and replaced it with the plan's Files-1 sentence word for word, with plain pipes (910 chars replaced by 1118). 122's step-3 sentence and every other line are unchanged (`git diff --stat`: 1 insertion, 1 deletion).
- `tests/test_pipeline_check.py`:
  - `_git_env()` added; `_git` now calls it and does nothing else differently.
  - `LIST_CMD_123`, `COUNT_CMD_123` and `RENAME_PHRASE_123` added next to `test_zero_count_rule_texts`.
  - `test_zero_count_rule_texts` keeps 118's asserts unchanged and gains P1-P6 as six separate `assert` statements. The docstring adds the item-123 sentence.
  - New `test_count_command_counts_deletes_and_renames`, 7 ids.
  - New `test_count_command_fails_closed`, 2 ids.
  - New helper `_count_repo(tmp_path)`, used by both new tests (see Deviations).

### File count (item 123's own rule, from the repo root)
```
$ git status --porcelain --no-renames -uall -- . ':!work' ':!logs'; echo "git exit $?"
 M .claude/agents/i2-builder.md
 M tests/test_pipeline_check.py
git exit 0
$ git status --porcelain --no-renames -uall -- . ':!work' ':!logs' | grep -c .
2
```
`<n>` = 2. Both listed paths were made by this round; there is no foreign path. The template's old pair of commands, for comparison (`git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'` printed 0; the same with `'^ M'` printed 2), gives the same total of 2 here, because this round has no delete or rename.

## Connectivity check
- [x] every new function/rule is used. `_git_env` is called by `_git` and by both new tests. `_count_repo` is called by `[git-*]`/`[*-edit]` ids and by `[unknown-option]`. LIST_CMD_123 and COUNT_CMD_123 are used by rt and the behaviour tests, RENAME_PHRASE_123 by rt. The new step-4 sentence is pinned by P1-P4 and checked by B0.
- [x] every input has a source and every output has a consumer. Tests read i2-builder.md (REPO) and fixture repos in tmp_path. Agent text output: I2's 05 and log `<n>` (this 05 uses it above).
- [x] every branch ends in a defined result. In the behaviour test an unknown case id raises AssertionError. A failed LIST (exit ≠ 0) fails B1 with stderr. No git on PATH gives a `NO_GIT` skip, shown under `-rs`, never a pass. In the agent text, `git exit` ≠ 0 means "the count is not computed and you stop".
- [x] no leftover TODOs or unused files (`git diff | grep -n TODO`: no output). No file was created outside work/.

Missing-data policy: there is no ccbot/ or config/ change (`git diff --stat HEAD -- ccbot/ config/` output: `exit 0`). The plan's grep on ccbot/ gives 38 hits, the same set as at base, with none new or changed. No dataclass and no `>`/`<` test was added. The two new test files' asserts compare exact strings, so a missing value fails.

### S0 pre-check
Before any edit, LIST printed no path and `git exit 0`, so neither target file had another item's uncommitted change. The step-0 pins after the edit (`grep -nF <phrase> .claude/agents/i2-builder.md`, line numbers):
```
(item 076) -> lines: 25
(item 071) -> lines: 20
(item 082) -> lines: 25
From item 090 (TIMED_FROM) -> lines: 25
(a `git worktree add --detach` worktree or a copied folder) -> lines: 19
05 (I2) / 06 (I3) has one column-0 `Scratch dir: -> lines: 19
Commit with `python3 scripts/commit_step.py <ID> -> lines: 25
```
All lie outside L21, which is the replaced step-4 line.

### S1 porcelain shapes (measured before any edit, `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-123-r1-g6i639k0/measure.sh`, config-free env as `_git_env()`)
```
git version 2.43.0
== c1
(i)
 D a/A
 M a/B
git exit 0
(ii) 2
(iii)
 D a/A
 M a/B
git exit 0
== c2
(i)
D  a/A
 M a/B
git exit 0
(ii) 2
(iii)
D  a/A
 M a/B
git exit 0
== c3
(i)
 D a/A
 M a/B
?? a/C
git exit 0
(ii) 3
(iii)
 D a/A
 M a/B
?? a/C
git exit 0
== c4
(i)
D  a/A
 M a/B
A  a/C
git exit 0
(ii) 3
(iii)
 M a/B
R  a/A -> a/C
git exit 0
== c5
(i)
A  a/W
git exit 0
(ii) 1
(iii)
A  a/W
git exit 0
== c6
(i)
 T a/A
git exit 0
(ii) 1
(iii)
 T a/A
git exit 0
== c7
(i)
git exit 0
(ii) 0
(iii)
git exit 0
== c8
(i)
 A a/N
git exit 0
(ii) 1
(iii)
 A a/N
git exit 0
== c9
(i)
D  a/A
 M a/B
A  a/C
git exit 0
(ii) 3
(iii)
 M a/B
R  a/A -> a/C
git exit 0
== c10
(i)
error: unknown option `no-such-option'
usage: git status [<options>] [--] [<pathspec>...]

    -v, --[no-]verbose    be verbose
    -s, --[no-]short      show status concisely
    -b, --[no-]branch     show branch information
    --[no-]show-stash     show stash information
    --[no-]ahead-behind   compute full ahead/behind values
    --[no-]porcelain[=<version>]
                          machine-readable output
    --[no-]long           show status in long format (default)
    -z, --[no-]null       terminate entries with NUL
    -u, --[no-]untracked-files[=<mode>]
                          show untracked files, optional modes: all, normal, no. (Default: all)
    --[no-]ignored[=<mode>]
                          show ignored files, optional modes: traditional, matching, no. (Default: traditional)
    --[no-]ignore-submodules[=<when>]
                          ignore changes to submodules, optional when: all, dirty, untracked. (Default: all)
    --[no-]column[=<style>]
                          list untracked files in columns
    --no-renames          do not detect renames
    --renames             opposite of --no-renames
    -M, --find-renames[=<n>]
                          detect renames, optionally set similarity index

git exit 129
error: unknown option `no-such-option'
usage: git status [<options>] [--] [<pathspec>...]

    -v, --[no-]verbose    be verbose
    -s, --[no-]short      show status concisely
    -b, --[no-]branch     show branch information
    --[no-]show-stash     show stash information
    --[no-]ahead-behind   compute full ahead/behind values
    --[no-]porcelain[=<version>]
                          machine-readable output
    --[no-]long           show status in long format (default)
    -z, --[no-]null       terminate entries with NUL
    -u, --[no-]untracked-files[=<mode>]
                          show untracked files, optional modes: all, normal, no. (Default: all)
    --[no-]ignored[=<mode>]
                          show ignored files, optional modes: traditional, matching, no. (Default: traditional)
    --[no-]ignore-submodules[=<when>]
                          ignore changes to submodules, optional when: all, dirty, untracked. (Default: all)
    --[no-]column[=<style>]
                          list untracked files in columns
    --no-renames          do not detect renames
    --renames             opposite of --no-renames
    -M, --find-renames[=<n>]
                          detect renames, optionally set similarity index

(ii) 0
== c11
(i)
git exit 0
(ii) 0
(iii)
git exit 0
```
Gate result, measured against prediction:
- c1 ` D a/A`, ` M a/B` / 2: match.
- c2 `D  a/A`, ` M a/B` / 2: match.
- c3 ` D a/A`, ` M a/B`, `?? a/C` / 3: match.
- c4 `D  a/A`, `A  a/C`, ` M a/B` / 3: match. (iii) has `R  a/A -> a/C`.
- c5 `A  a/W` / 1: match. (iii) is `A  a/W`, 1 line, so k5 = 1.
- c6 ` T a/A` / 1: match.
- c7 no path, `git exit 0` / 0: match.
- c8 ` A a/N` / 1: match.
- c9 same as c4 / 3: match. Its (iii) also shows `R`.
- c11 no path, `git exit 0` / 0: match.
- c10: exit 129, no stdout line, and the piped count prints `0`, as predicted.

10 of 10 gated cases match, so the gate passed. Since k5 = 1, M3's expected count is 2 + 0 = 2. It was written into the runner before the run.

## Test output (pasted, not summarized)
Base suite. Worktree `base` at caf8b24, before any 123 edit and before I3 122's FAIL commit d60ef77: `1252 passed, 1 skipped in 161.59s (0:02:41)`. Collected: `1253 tests collected in 2.20s`.

Build suite. Repo root, `python3 -m pytest -q`, last lines:
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1260 passed, 1 skipped in 182.80s (0:03:02)
```
Suite: 1 failed, 1260 passed, 1 skipped in 182.80s (0:03:02)

Collected at build: `1262 tests collected in 0.54s`, so the delta is 1262 - 1253 = +9, as planned (7 + 2). The one failure is the item-071 case. I3 122 committed its FAIL 06 (d60ef77) while this build ran, and the failing assert lines are:
```
E             I3 FAIL: 122
E             A1 FAIL: none
E             INCOMPLETE: none
E             UNTRACKED CHANGE: none
E             STASH: none
E             SKIPPED: none
```
The only failing line is `I3 FAIL: 122`, an item sent back, so it is expected and not a defect of this build (item 071). `python3 scripts/check_pipeline.py` exits 1 for the same reason. Its non-complete lines are `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`, `123: in progress (FULL: next 05)`, `I3 FAIL: 122`, and `RULE NOT SEEN: 083 (...)` (unchanged, pinned by the test as expected). It also prints `MAIN AHEAD: origin/main has 1 commits not in HEAD; merge it before building (item 051)`. That commit is 8ee7fce, the daily audit, and it changes only `logs/audit/2026-11-28.md` and `logs/efficiency/2026-11-28.md` (`git diff --stat HEAD...origin/main`). It does not touch either file this item changes. I did not merge it, because the merge belongs to the orchestrator (see Deviations).

New ids, run from the repo root with `-rs`: `python3 -m pytest -q -rs -p no:cacheprovider tests/test_pipeline_check.py -k "count_command"` gives `9 passed, 686 deselected in 14.45s`, with no skip line, so 0 skips for the 9 new ids. With rt included (`-k "zero_count or count_command"`): `11 passed, 684 deselected in 6.40s`.

`python3.11 -m py_compile tests/test_pipeline_check.py`: `py_compile exit 0`.

### S5 mutants
The runner is `/tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-123-r1-g6i639k0/mutants.py`. It ran in worktree `mut` (HEAD 64b592d = the built files; before the first mutant, `cmp` against the main checkout passed for both files). Each mutant asserts its replaced text occurs the stated number of times, runs `-q -p no:cacheprovider -rfs tests/test_pipeline_check.py`, and restores with `git checkout HEAD -- <files>`, then asserts the worktree is clean. BUILD's one failure is `test_repo_pipeline_has_no_skipped_items`. It fails because scratch commit 64b592d has no 123 step file (UNTRACKED CHANGE: 64b592d ...) and exists only in the scratch worktree. It is subtracted from every row as the baseline, and the runner prints it. Bytecode guard, then the runner output, whole:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-123-r1-g6i639k0/pyc-a5xhzlf2
    BUILD baseline failure (scratch commit only, not counted): test_repo_pipeline_has_no_skipped_items
BUILD | unmutated | expected 0 | failed 0 | OK | 1 failed, 694 passed in 180.95s (0:03:00)
M1 | delete ' --no-renames' (2x) in i2 text | expected 8 | failed 8 | OK | 9 failed, 686 passed in 166.99s (0:02:46)
    test_count_command_counts_deletes_and_renames[edit-work-logs-only]
    test_count_command_counts_deletes_and_renames[git-mv-copies-config]
    test_count_command_counts_deletes_and_renames[git-mv-edit]
    test_count_command_counts_deletes_and_renames[git-mv-from-work]
    test_count_command_counts_deletes_and_renames[git-rm-edit]
    test_count_command_counts_deletes_and_renames[mv-edit]
    test_count_command_counts_deletes_and_renames[rm-edit]
    test_zero_count_rule_texts
M2 | append old ^?? command to step 4 | expected 1 | failed 1 | OK | 2 failed, 693 passed in 184.98s (0:03:04)
    test_zero_count_rule_texts
M3 | drop --no-renames from COUNT in text and COUNT_CMD_123 | expected 2 | failed 2 | OK | 3 failed, 692 passed in 193.94s (0:03:13)
    test_count_command_counts_deletes_and_renames[git-mv-copies-config]
    test_count_command_counts_deletes_and_renames[git-mv-edit]
M4 | grep -c . -> grep -c '^ M' in text and COUNT_CMD_123 | expected 7 | failed 7 | OK | 8 failed, 687 passed in 194.18s (0:03:14)
    test_count_command_counts_deletes_and_renames[git-mv-copies-config]
    test_count_command_counts_deletes_and_renames[git-mv-edit]
    test_count_command_counts_deletes_and_renames[git-mv-from-work]
    test_count_command_counts_deletes_and_renames[git-rm-edit]
    test_count_command_counts_deletes_and_renames[mv-edit]
    test_count_command_counts_deletes_and_renames[rm-edit]
    test_zero_count_rule_texts
M5 | echo "git exit $?" -> echo "exit $?" in text | expected 1 | failed 1 | OK | 2 failed, 693 passed in 208.64s (0:03:28)
    test_zero_count_rule_texts
M7 | 'old and new paths outside' -> 'paths outside' | expected 1 | failed 1 | OK | 2 failed, 693 passed in 221.10s (0:03:41)
    test_zero_count_rule_texts
M8 | delete '(item 123)' | expected 1 | failed 1 | OK | 2 failed, 693 passed in 213.82s (0:03:33)
    test_zero_count_rule_texts
M9 | delete " ':!logs'" in text (2x) and LIST_CMD_123 | expected 1 | failed 1 | OK | 2 failed, 693 passed in 192.53s (0:03:12)
    test_count_command_counts_deletes_and_renames[edit-work-logs-only]
ROWS 8 OK 8 DEVIATION 0
runner exit 0
```
Mutant rows: 8

| M | Edit | Expected | Failed (new vs BUILD) | Result |
|---|---|---|---|---|
| M1 | delete ` --no-renames` (2x) in the i2 text | 8 | 8 | killed |
| M2 | append the old `^??` count command to step 4 | 1 | 1 (rt, P5) | killed |
| M3 | drop ` --no-renames` from COUNT in the text and in COUNT_CMD_123 | 2 (k5 = 1) | 2 | killed |
| M4 | `grep -c .` → `grep -c '^ M'` in the text and in COUNT_CMD_123 | 7 | 7 | killed |
| M5 | `; echo "git exit $?"` → `; echo "exit $?"` | 1 | 1 (rt, P1) | killed |
| M7 | "old and new paths outside" → "paths outside" | 1 | 1 (rt, P3) | killed |
| M8 | delete "(item 123)" | 1 | 1 (rt, P4) | killed |
| M9 | delete ` ':!logs'` (2x text) and in LIST_CMD_123 | 1 | 1 (`[edit-work-logs-only]`) | killed |

All 8 are killed, and each failing set equals the plan's traced set: M1 is rt plus 7 B, M4 is rt plus 6 B with no `[edit-work-logs-only]`, M3 is `[git-mv-edit]` and `[git-mv-copies-config]`. 122's `Mutant rows:` check (MUTANT_ROWS_FROM = 124) does not apply to 123. The marker is given here only for the record.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: .claude/agents/i2-builder.md, tests/test_pipeline_check.py; no ccbot/, config/ or data/ file)

## Deviations from plan
- Added the helper `_count_repo(tmp_path)`. The plan says the `[unknown-option]` case uses "a committed temp repo as above", so one helper builds the a/A, a/B, work/W, logs/L repo for both new tests instead of a copy. Its behaviour is the plan's step 2 exactly.
- Two small guards that the plan does not name: an unknown case id raises AssertionError, so the branch never silently passes, and `[unknown-option]` asserts that the `.replace` changed the string.
- The `[no-git]` case runs with `cwd=tmp_path`. No repo is needed, because git is not found.
- The mutant runner subtracts BUILD's one baseline failure. It comes from the scratch-only commit, as explained above.
- I did not merge origin/main 8ee7fce (logs only), although check_pipeline prints MAIN AHEAD. I leave that to the orchestrator, because it changes no file this item touches.

## Recurring issues checked (item 013)
- RI-001 (ESCALATED): every porcelain shape the sentence relies on was measured in S1 before the edit (10 of 10 gated cases match), and the behaviour ids pin c1-c5, c9 and c11. RI-001: ESCALATED, unchanged by this item (agent-text guardrail; condition is R3 hand-off, not this build).
- RI-014 (OPEN): no history read. The tests use a fresh `git init` in tmp_path. RI-014: OPEN, unchanged.
- RI-002: the false-zero shape (git fails, so COUNT reads 0) is pinned by `[unknown-option]`, and the exit is pasted above. RI-002: GUARDED, unchanged.
- RI-006: every count above comes from a command: the file count, the collected delta (1262 - 1253 from two `--collect-only` lines), and the mutant rows from the runner's `ROWS 8`. RI-006: GUARDED, unchanged.
- RI-008: `python3.11 -m py_compile` exit 0, with no nested same-quote f-strings. RI-008: GUARDED.
- RI-009: mutants and the base run were done in my own mkdtemp worktrees. I named foreign paths (none), and no stash was used. RI-009: GUARDED.
- RI-010 / RI-012: text pins plus negative pins P5/P6, and a behaviour test of the pinned string. RI-010: GUARDED. RI-012: GUARDED.
- RI-015: every mutant run used PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (`True <pyc dir>` pasted). RI-015: GUARDED.
- RI-004/005/007: the Self-check counts were re-checked against the measured lines (all match). RI-007: GUARDED.
- Not applicable: RI-003, RI-011, RI-013.

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113). This item changes `.claude/agents/i2-builder.md` (a RULE_PATH); the person approves the step-4 sentence in PR review.
