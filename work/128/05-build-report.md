# 05 Build report - 128
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-128-r1-n0nydr7r

Build base: `9640c774558cc83656c7714ee008cfdba530ccc5` (HEAD of daily-fixes/2026-11-29 when the build started; it moved from fdeaf6a by 126's I1 commit, which touches only work/126). Both scratch worktrees (`base/`, `mut/`) were made inside the scratch dir with `git worktree add --detach` at that commit. The pyc dir is `pyc-hdw87a5q` inside the scratch dir. git 2.43.0.

## Changes made (file: what changed)
- `.claude/agents/i2-builder.md`, step 4 (found by the text `4. Write \`work/<ID>/05-build-report.md\``):
  - "Every round, from the repo root, paste" became "Every round, paste".
  - Both commands now read `env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'`. One is followed by `; echo "git exit $?"`, the other by ` | grep -c .`.
  - After "(item 123)." I added: "The `/` after each `:` (top magic) makes both commands select the same paths from any folder in the checkout, and `env -u GIT_LITERAL_PATHSPECS` keeps that magic on (item 128)."
  - L25 "run from the repo root" is unchanged.
- `tests/test_pipeline_check.py`. I found each block by text. Item 127's edits at 217bdf5 did not touch these blocks, so the plan's edits applied as written.
  - (a) `LIST_CMD_123` is now NEW. `COUNT_CMD_123` is unchanged and follows it.
  - (b) `test_zero_count_rule_texts` has 3 new asserts: the positive pin "from any folder in the checkout" + "(item 128)", the negative pin `-- . ':!work' ':!logs'`, and the negative pin "Every round, from the repo root, paste". Its docstring now names Item 128.
  - (c) `test_count_command_counts_deletes_and_renames` has 3 new ids, `from-subdir`, `from-work-dir` and `literal-pathspecs-env`, each with want 2. `cwd = repo` and `env = _git_env()` are set before the if-chain, and both `subprocess.run` calls use `cwd=cwd, env=env`. The docstring names item 128 and S1 rows P1b, P1c and P8.
  - `test_count_command_fails_closed` is unchanged.

## Connectivity check
- [x] every new function/rule is used: the new step-4 sentence is pinned by `test_zero_count_rule_texts`. The NEW command is pinned by `LIST_CMD_123`/`COUNT_CMD_123`, which the 10 count ids and the 2 fails-closed ids run.
- [x] every input has a source, every output has a consumer: the cwd and env of each new id come from its case branch. The count goes to the assert, and to the 05 count and the I2 log `<n>`.
- [x] every branch ends in a defined result: an unknown case raises AssertionError. git or env failing gives exit ≠ 0 (`[no-git]` exits 127 because the empty PATH has no `env`, and `[unknown-option]` still fails, see T3). env without `-u` exits 125, and the step-4 stop rule then applies (plan Extra research 1).
- [x] no leftover TODOs or unused files: none added.
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`): 38 hits, all from before this item. This item has no new or changed hit because `git diff --stat -- ccbot/` is empty. No dataclass or `>`/`<` code was added (the change is to tests and agent text only).

## S1 (T1 gate, measured before any edit)
The scratch repo `t1repo-*` was built by hand by `t1.sh` in the scratch dir. Its shape is `_count_repo`: a/A, a/B, work/W and logs/L committed. Then `rm a/A`, a/B edited, a line appended to work/W and logs/L, and `mkdir c`. Identity and config came from env (`GIT_CONFIG_GLOBAL=/dev/null`). NEW = `env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'`. OLD = `git status --porcelain --no-renames -uall -- . ':!work' ':!logs'`. The count is the same command followed by ` | grep -c .`.

```
P1 | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' |  D a/A  M a/B git exit 0 | count 2 | pred 2 | match
P1b | cwd=c | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' |  D a/A  M a/B git exit 0 | count 2 | pred 2 | match
P1c | cwd=work | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' |  D a/A  M a/B git exit 0 | count 2 | pred 2 | match
P2 | cwd=c | env=none | git status --porcelain --no-renames -uall -- . ':!/work' ':!/logs' | git exit 0 | count 0 | pred 0 | match
P3 | cwd=c | env=none | git status --porcelain --no-renames -uall -- ':/' ':!work' ':!/logs' |  D a/A  M a/B  M work/W git exit 0 | count 3 | pred 3 | match
P4 | cwd=c | env=none | git status --porcelain --no-renames -uall -- ':/' ':!work' ':!logs' |  D a/A  M a/B  M logs/L  M work/W git exit 0 | count 4 | pred 4 | match
P5 | cwd=c | env=none | git status --porcelain --no-renames -uall -- ':' ':!/work' ':!/logs' | git exit 0 | count 0 | pred 2 | DIFF
P6 | cwd=. | env=GIT_LITERAL_PATHSPECS=1 | git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | git exit 0 | count 0 | pred 0 | match
P7 | cwd=. | env=GIT_LITERAL_PATHSPECS=1 | git status --porcelain --no-renames -uall -- . ':!work' ':!logs' |  D a/A  M a/B  M logs/L  M work/W git exit 0 | count 4 | pred 4 | match
P8 | cwd=. | env=export GIT_LITERAL_PATHSPECS=1; | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' |  D a/A  M a/B git exit 0 | count 2 | pred 2 | match
C1-old-from-work | cwd=work | env=none | git status --porcelain --no-renames -uall -- . ':!work' ':!logs' |  M work/W git exit 0 | count 1 | pred 1 | match
old-from-c | cwd=c | env=none | git status --porcelain --no-renames -uall -- . ':!work' ':!logs' | git exit 0 | count 0 | pred 0 | match
root-rm-edit | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' |  D a/A  M a/B git exit 0 | count 2 | pred 2 | match
root-git-rm-edit | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | D  a/A  M a/B git exit 0 | count 2 | pred 2 | match
root-mv-edit | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' |  D a/A  M a/B ?? a/C git exit 0 | count 3 | pred 3 | match
root-git-mv-edit | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | D  a/A  M a/B A  a/C git exit 0 | count 3 | pred 3 | match
root-git-mv-copies-config | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | D  a/A  M a/B A  a/C git exit 0 | count 3 | pred 3 | match
root-git-mv-from-work | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | A  a/W git exit 0 | count 1 | pred 1 | match
root-edit-work-logs-only | cwd=. | env=none | env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | git exit 0 | count 0 | pred 0 | match
```
(Columns: id | cwd | env | command | listing, newlines shown as spaces, then `git exit` | count | prediction | match.)

Gate result: P1, P1b, P1c, P8 and the 7 root shapes (2,2,3,3,3,1,0) all match, so the build went ahead. P2, P3, P4, P6 and P7 match too, and the C1 old command from `work/` gives 1, as C1 predicted. P5 does not match: 03 predicted "2 or a git error". The measured result is count 0 with `git exit 0`, so from `c/` a bare `:` selects the cwd (c/, which is empty) and not the top. P5 is info only, not a gate value. Its one effect is on m6: m6 was expected to be EQUIVALENT if it survived, and it is in fact killed by `[from-subdir]` and `[from-work-dir]` (see Deviations).

## Test output (pasted, not summarized)
T2 (`grep -cF` line counts on i2-builder.md, base 9640c77 vs head working tree):
```
[-- . ':!work' ':!logs'] base=1 head=0
[Every round, from the repo root, paste] base=1 head=0
[from the repo root] base=2 head=1
[env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"] base=0 head=1
[env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .] base=0 head=1
[(item 128)] base=0 head=1
```
(At the base, `-- . ':!work' ':!logs'` occurs twice on one line, so `-c` prints 1 line.)

T3 at the build base (worktree `base/`, unedited). BASE = 11:
```
...........                                                              [100%]
11 passed, 713 deselected in 1.72s
```
T3 at head (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py -k "zero_count or count_command"`). The result is 14 = BASE + 3, with 0 skipped:
```
..............                                                           [100%]
14 passed, 713 deselected in 2.97s
```
T3 base probe. In worktree `base/`, I copied in head's tests file, set `LIST_CMD_123` back to OLD and left the i2 text at the base form. Afterwards I restored the file with `git checkout HEAD -- tests/test_pipeline_check.py`. All 3 new ids fail, measured 0, 1 and 4 (C1 predicted 0, 1, 4). `test_zero_count_rule_texts` also fails on the new positive pin, as expected at the base text:
```
__________________________ test_zero_count_rule_texts __________________________
E       assert ('from any folder in the checkout' in '---\nname: i2-builder\ndescription: Implementation team, step 2. B...
__________ test_count_command_counts_deletes_and_renames[from-subdir] __________
E       assert '0\n' == '2\n'
_________ test_count_command_counts_deletes_and_renames[from-work-dir] _________
E       assert '1\n' == '2\n'
_____ test_count_command_counts_deletes_and_renames[literal-pathspecs-env] _____
E       assert '4\n' == '2\n'
4 failed, 10 passed, 713 deselected in 2.58s
```

T4 mutants. The runner is `mutants.py` in the scratch dir, run in worktree `mut/` at 9640c77. For each row it writes head's i2 text and tests file, applies one edit, runs the targeted `-k` set and a `--collect-only`, then restores both files with `git checkout <base> -- <files>`. Edit scopes:
- m1, m2, m3 and m6 edit both i2 command occurrences and the `LIST_CMD_123` line.
- m4 matches only `env -u GIT_LITERAL_PATHSPECS git status` (the 2 commands plus `LIST_CMD_123`). The explanatory sentence stays intact, per C2.
- m5 replaces the head step-4 line with the base step-4 line, in the text only.
- m7 makes "Every round, paste" read "Every round, from the repo root, paste", in the text only.

Env guard (item 107):
```
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i2-128-r1-n0nydr7r/pyc-hdw87a5q
```
Runner output:
```
BASE | exit 0 | collected 14 (same ids) | 14 passed, 713 deselected in 1.89s | failed 0: - | baseline
m1 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 2.47s | failed 2: test_count_command_counts_deletes_and_renames[from-subdir], test_count_command_counts_deletes_and_renames[from-work-dir] | KILLED
m2 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 2.01s | failed 2: test_count_command_counts_deletes_and_renames[from-subdir], test_count_command_counts_deletes_and_renames[from-work-dir] | KILLED
m3 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 2.29s | failed 2: test_count_command_counts_deletes_and_renames[from-subdir], test_count_command_counts_deletes_and_renames[from-work-dir] | KILLED
m4 | exit 1 | collected 14 (same ids) | 1 failed, 13 passed, 713 deselected in 1.74s | failed 1: test_count_command_counts_deletes_and_renames[literal-pathspecs-env] | KILLED
m5 | exit 1 | collected 14 (same ids) | 11 failed, 3 passed, 713 deselected in 2.79s | failed 11: test_count_command_counts_deletes_and_renames[edit-work-logs-only], test_count_command_counts_deletes_and_renames[from-subdir], test_count_command_counts_deletes_and_renames[from-work-dir], test_count_command_counts_deletes_and_renames[git-mv-copies-config], test_count_command_counts_deletes_and_renames[git-mv-edit], test_count_command_counts_deletes_and_renames[git-mv-from-work], test_count_command_counts_deletes_and_renames[git-rm-edit], test_count_command_counts_deletes_and_renames[literal-pathspecs-env], test_count_command_counts_deletes_and_renames[mv-edit], test_count_command_counts_deletes_and_renames[rm-edit], test_zero_count_rule_texts | KILLED
m6 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 2.43s | failed 2: test_count_command_counts_deletes_and_renames[from-subdir], test_count_command_counts_deletes_and_renames[from-work-dir] | KILLED
m7 | exit 1 | collected 14 (same ids) | 1 failed, 13 passed, 713 deselected in 1.82s | failed 1: test_zero_count_rule_texts | KILLED
ROWS 7
```
BASE exits 0 with 14 ids, and every row collects the same 14 ids. Every id that fails also passes in BASE (RI-016).

Mutant rows: 7

| Mutant | Edit | Expected (04) | Failed vs BASE | Result |
|---|---|---|---|---|
| m1 | `':/'` to `.` (2 commands + LIST) | `[from-subdir]`, `[from-work-dir]` | `[from-subdir]`, `[from-work-dir]` | killed |
| m2 | `':!/work'` to `':!work'` | `[from-subdir]`, `[from-work-dir]` | `[from-subdir]`, `[from-work-dir]` | killed |
| m3 | `':!/logs'` to `':!logs'` | `[from-subdir]`, `[from-work-dir]` | `[from-subdir]`, `[from-work-dir]` | killed |
| m4 | drop `env -u GIT_LITERAL_PATHSPECS ` (C2 scope) | `[literal-pathspecs-env]` | `[literal-pathspecs-env]` | killed |
| m5 | pre-128 step-4 line, text only | rule-texts + 10 count ids = 11 | the same 11 | killed |
| m6 | `':/'` to `':'` | measured (EQUIVALENT if it survives) | `[from-subdir]`, `[from-work-dir]` | killed |
| m7 | "from the repo root, " put back, text only | `test_zero_count_rule_texts` | `test_zero_count_rule_texts` | killed |

T5. The full suite at the build base (worktree `base/`, unedited, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider`) printed, last line:
```
1 failed, 1318 passed, 1 skipped in 223.92s (0:03:43)
```
Its failing check lines were `I3 FAIL: 122`, `A1 FAIL: none`, `INCOMPLETE: none` and `SKIPPED: none`.

Full suite at head (`python3 -m pytest -q` from the repo root), tail:
```
tests/test_pipeline_check.py:245: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1321 passed, 1 skipped in 144.02s (0:02:24)
```
Suite: 1 failed, 1321 passed, 1 skipped in 144.02s (0:02:24)

Collected 1320 at the base and 1323 at head, a delta of +3. The one failure is `test_repo_pipeline_has_no_skipped_items`. Its assertion text has `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 122`, with `A1 FAIL: none`, `INCOMPLETE: none`, `SKIPPED: none` and `UNTRACKED CHANGE: none`. That is the item-071 exception: it is expected and is not a defect of this build. `python3 scripts/check_pipeline.py` exits 1 for the same reason (`I3 FAIL: 122`, `STASH: none`, `SKIPPED: none`, `INCOMPLETE: none`).

`python3.11 -m py_compile tests/test_pipeline_check.py`: `py_compile exit 0`.

Step-4 count (this round, NEW commands, from the repo root):
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M .claude/agents/i2-builder.md
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
2
```
The same count from `work/` also prints `2`. Both listed paths are this round's. No foreign path is listed: the untracked `work/126/04-build-plan.md`, if still present, is under work/ and is excluded.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: `.claude/agents/i2-builder.md`, `tests/test_pipeline_check.py`; no ccbot/, config/ or data/ file)

## Deviations from plan
- P5 (info only) was measured at 0 with `git exit 0`. 03 predicted "2 or a git error". So m6 (`':/'` to `':'`) is not EQUIVALENT: `[from-subdir]` and `[from-work-dir]` kill it. Under the plan this needs no change. 03 Holes row 96 ("may give the same 2 from any cwd (a possible EQUIVALENT mutant)") is contradicted by the measurement. That is a prediction and not a Self-check row 1-3 or a docstring, so I record it here for R3/I3 as info and did not send it back.
- The build base is 9640c77, not the 217bdf5/fdeaf6a named in the task. HEAD moved by 126's I1 commit (work/126 only), and the blocks edited here are identical.
- No other deviation. The edits are exactly as in 04 Files 1 and 2.

`RULES BRANCH:` not changed by this item (no edit to check_pipeline/check_handoff/templates). The rule file changed is `.claude/agents/i2-builder.md`. The PR body must quote the old and new step-4 line from `git show 9640c77:.claude/agents/i2-builder.md` (map step 5, RULE_PATH). What changes for I2: the count commands no longer need to be run from the repo root. They carry `env -u GIT_LITERAL_PATHSPECS` and top-magic pathspecs.

## Recurring issues checked (item 013)
RI-001: ESCALATED (unchanged). Every new want (2, 2, 2) rests on a measured S1 row (P1b, P1c, P8) dated 2026-11-30, git 2.43.0. None was assumed.
RI-014: OPEN (unchanged). There is no history or clone-depth dependence: the fixtures use their own `git init` repo.
RI-016: OPEN (held here). The BASE row exits 0 with the same 14 ids as every row, and kills are counted only for ids that pass in BASE.
GUARDED entries also checked:
RI-002: GUARDED (held). The false 0 with `git exit 0` from a subfolder or under GIT_LITERAL_PATHSPECS (base probe 0/1/4) is now caught by 3 ids. env or git failure stays exit ≠ 0 (`[no-git]`, `[unknown-option]` pass).
RI-004/RI-005: GUARDED (held). The wants were re-derived and measured (4 changed − 2 excluded = 2).
RI-006: GUARDED (held). `Mutant rows: 7` is copied from the runner's `ROWS 7`, and the file counts come from the pasted commands.
RI-007: GUARDED (held). FULL scope, and 01-04 existed before the build.
RI-008: GUARDED (held). py_compile on 3.11 passed.
RI-009: GUARDED (held). Probes ran only in scratch worktrees, with no foreign path in the listing, edits found by text and no git stash.
RI-010: GUARDED (held). The clause is pinned by behaviour (3 ids) plus negative text pins (m7 killed).
RI-012: GUARDED (held). The pins use the exact phrase "Every round, from the repo root, paste", not bare "from the repo root" (T2: L25 still holds it).
RI-015: GUARDED (held). The env line is pasted, and every mutant/probe run set both variables.
Not applicable: RI-003, RI-011, RI-013.
