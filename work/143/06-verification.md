# 06 Verification - 143
Verdict: FAIL (round 1; earlier rounds: none)
Sent back to: I1 I2
Scratch dir: /home/claude/scratch/i3-143-r1-uega28l3

Inputs: work/143/request.md, 01-05, build commit 2f41b19 (five files + 05 build part), head c9708f6 (05 rest + I2 log line). Full clone (`git rev-parse --is-shallow-repository` printed `false`; `remote.origin.fetch` is `+refs/heads/*:refs/remotes/origin/*`). No `git stash` run. Every python3 command carried `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<a pyc- dir made by mkdtemp inside the scratch dir>`; no `-I`/`-E` command was run.

## I1 audit (plan vs research)
- 03 Status READY; check_handoff PASS (re-run below). 04 follows 03's map: I checked by script that 04's T143_RUN and T143_TPL fences equal 03's character for character, and that 04's T143_I2 equals 03's T143_I2 with exactly the C1 sentence inserted after "...so a new or changed line is not covered." (`True` for all three, scratch cmp.py). Every 03 row (K1-K6, Q1-Q6, steps 1-7, Limits, Missing inputs, Self-check) has a line in 04's Rule trace. C2-C5 are sourced (mutants.py L1-L23, tests L231-L260, git-scm worktree/gitrevisions) and change process only. The added mutant a5 is sourced (C1). No unsourced addition apart from F-1 below.
- **F-1 (I1, the C1 sentence, RI-001 shape): the added condition matches every check_pipeline output this repo can produce, so the clause it guards can never apply.** T143_I2 (04 L44, now i2-builder.md L20) says the parent output does not count, and "no line is covered by it", if "it prints `not checked` lines". check_pipeline prints two such lines on every run of this repo, at every commit, from long-closed items: `LOG TIME: none (not checked: 048: ...)` and `LOG BATCH: none (not checked: 083: ...)`. Measured: `grep -c 'not checked'` printed `2` on the parent 4cbe362, on the build 2f41b19, on head c9708f6 and on origin/main bf2b5e8 (my runs below), and I2's own parent run printed `2` too (05 L668). `grep -l 'not checked: 048'` finds the line in every recent 05 that pasted a check_pipeline output (130, 132, 133, 134, 136, 139, 143, 148). So the count of parent outputs that meet the C1 condition as written is 0 of every output measured, and the approved parent-commit clause (request.md L15, the item's main change) is dead by its own text. 03's Missing inputs row meant a shallow clone ("or a shallow clone (`not checked` lines)"). I1 widened it to any `not checked` line and never counted how many outputs pass. Fix for I1: name only the `not checked` cases that mean the git comparison was not computed, for example the shallow / single-branch forms of run-item.md L12-L13 (`shallow clone:` line, `INCOMPLETE NOT CHECKED:`, a git line reading `not checked` that does not also appear at the build commit). The wording is I1's call. Re-check it against the two permanent lines above and give a computed count (outputs that meet the condition / outputs measured), then update T143_I2, the test constant and mutant a5's anchor if it moves. I1 listed C1 as its own clarification that "only narrows" (04 Fit check). This one narrows the clause to nothing. If I1 judges the corrected wording to be a change in substance, it needs the person's OK first.
- Observation (info, not a finding): once the branch is pushed, a check_pipeline run in a worktree of the parent shows this item's own branch as `IN PR: 143`, `143: IN PR (...)` and `RULES BRANCH: origin/daily-fixes/2026-12-09 ...` (my parent run below; I2's run before the push did not). None of these is a failing line of the repo test at head, so it changes no class here. But the parent output depends on the remote state at the time it is run, and a round-2 parent run will show it. I1 may want one clause saying that lines naming this item's own branch are compared at the build too (04 Extra research 1 already says that HEAD-relative lines can differ).

## I2 audit (build vs plan)
- Files 1-5 match 04 line by line (scratch cmp.py, run on `git show` of 4cbe362 and 2f41b19):
  - i2-builder.md: 25 lines before and after. New L20 == old L20 + " " + T143_I2 (`True`). Every other line is unchanged (`True`).
  - run-item.md: new == old + ["", T143_RUN] (`True`).
  - templates/build-report.md: new == old[:12] + [T143_TPL] + old[12:] (`True`), directly below the item-122 line.
  - templates/verification.md: new == old[:10] + [T143_TPL] + old[10:] (`True`).
  - tests: the T143_I2/T143_RUN/T143_TPL constants exec'd from 2f41b19's tests/test_pipeline_check.py equal 04's fences (`True True True`). The three test functions are 04's code unchanged (read in `git show 2f41b19`). Backticks are 12 / 8 / 10, all even.
- No ccbot/, config/ or scripts/ file changed. Commit order follows item 053/124: build + 05 build part (2f41b19), then 05 rest + I2 log line (c9708f6, subject = the `--log` line). `logs/implementation/2026-12-10.md` holds only the I2 line.
- Connectivity: each text sits where its reader reads it (I2 step 3; run-item.md, read by the orchestrator; both templates), and each is pinned by a new test that is collected and passes. Missing-data grep: no ccbot/ change; 05's added-lines grep is reasonable (no new hit). Compound checks: 04 says none, so no `scripts/conjuncts.py` run is due (05 or 06).
- **F-2 (I2): 05 applies a narrower rule than the text it built, and does not list that as a deviation.** 05 L668 writes "Parent-commit clause: computed (... no `not checked` line from a shallow clone; `grep -c "not checked" cp-par.txt` printed `2`, and those are the long-standing `LOG TIME`/`LOG BATCH` info notes ...)". Under the text I2 had just written (F-1), those 2 lines make the clause `not computed`, so the `LOOP LIMIT: 122` line is (c) not covered, not (b). I2 saw the conflict and its reading is the sensible one, but 05 "Deviations from plan" says "3. Otherwise none". A reading that departs from the letter of the rule under test is a deviation and goes in that list (and to I1). Fix for I2: rebuild with I1's corrected wording and redo the step 7 classification under it.
- Step 7 classification otherwise re-done and confirmed (my parent/build/head runs below): `I3 FAIL: 122` and `122: I3 FAIL (...)` are (a). `LOOP LIMIT: 122 (...)` is the same whole line at 4cbe362 and 2f41b19 (absent from the diff). `INCOMPLETE: 143 (...)` at the build is this item's own and is gone at head c9708f6 (`INCOMPLETE: none`, diff below). No joined line. C4: 2f41b19^ = 4cbe362 holds no I2 commit of this item.
- Expected results met: passed = 1884 + 4 = 1888 (my run, same as 05); the only failure is `test_repo_pipeline_has_no_skipped_items`; all mutants KILLED with BASE exit 0, 6 ids.
- 05's own markers: I2's runner lines (quoted in prose, not as evidence here): run 1 printed ROWS 4, run 2 printed ROWS 1, each with BASE exit 0 | 6 ids | 2f41b19b8f5c.

## Tests re-run (output)
check_handoff (from the repo root, 00:05 UTC 2026-12-10):
```
$ python3 scripts/check_handoff.py 143; echo "exit $?"
sources count (unique URLs in 01-research.md): 1
fact-check rows: 48
totals line: 48 rows -> 46 as-is, 2 fixed, 0 removed
PASS
exit 0
```

Full suite, in my own detached worktree of head c9708f6 (`git worktree add --detach /home/claude/scratch/i3-143-r1-uega28l3/wt-head c9708f6`), 00:05:41 to 00:10:46 UTC:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-143-r1-uega28l3/pyc-svhg15rv python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i3-143-r1-uega28l3/pyc-svhg15rv
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-143-r1-uega28l3/pyc-svhg15rv python3 -m pytest -q -p no:cacheprovider
tests/test_pipeline_check.py:248: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1888 passed, 1 skipped in 304.34s (0:05:04)
```
Same counts as 05 (`1 failed, 1888 passed, 1 skipped`). Its non-complete `E` lines (from the whole output, not the first failed assert):
```
E             122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))
E             143: in progress (FULL: next 06)
E             144: in progress (FULL: next 05)
E             145: in progress (FULL: next 05)
E             STUCK: none
E             AWAITING A1: none
E             IN PR: none
E             OPEN BRANCHES (not merged into HEAD):
E               origin/claude/project-thread-f64g3k: items none; merges cleanly; last commit 2026-12-09 (1 days)
E               origin/claude/wheel-realtest-147: items 147; CONFLICTS: logs/research/2026-12-07.md; last commit 2026-12-07 (3 days)
E             RULES BRANCH: none
E             ID CLASH: none
E             I3 FAIL: 122
E             A1 FAIL: none
E             LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
E             INCOMPLETE: none
E             RULE NOT SEEN: 083 (05 added in cfc0634 without TESTS_FORMAT_FROM (076): judged by I2_BEFORE; 06 added in cfc0634 without VERDICT_FROM (071): judged by no Sent-back check; item 084)
E             LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
E             LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: no pytest time in 05/06/I2 line; 054: no pytest time in 05/06/I2 line; 055: no pytest time in 05/06/I2 line; 056: no pytest time in 05/06/I2 line; 058: no pytest time in 05/06/I2 line; 059: no pytest time in
E             UNTRACKED CHANGE: none
E             ADOPTS: 148 f98d552 CLEARED
E             RESEARCH CODE: none
E             REAL-DATA FIELD: none
E             UNCOMMITTED STEP: none
E             STASH: none
E             ORPHAN LOG: none
E             UNREADABLE: none
E             INBOX: none
E             SKIPPED: none
E             
E           assert 1 == 0
```
`tests/test_safety.py::test_every_py_compiles_on_oldest_python` ran and passed (`python3.11` at /usr/bin/python3.11; python3.10 not on PATH): `tests/test_safety.py::test_every_py_compiles_on_oldest_python PASSED`. It did not skip.

check_pipeline at the parent 4cbe362, the build 2f41b19 and head c9708f6, each in its own detached worktree inside my scratch dir (added with `git worktree add --detach`, removed with `git worktree remove`), about 00:07 UTC. All three exited 1, with 173 lines each. `diff parent build`:
```
143c143
< 143: IN PR (origin/daily-fixes/2026-12-09 has 01 02 03 04 05; was in progress here)
---
> 143: in progress (FULL: next 06)
150c150
< IN PR: 143
---
> IN PR: none
155c155
< RULES BRANCH: origin/daily-fixes/2026-12-09 changes .claude/agents/i2-builder.md, .claude/commands/run-item.md, templates/build-report.md, templates/verification.md; build new items on top of it (item 049)
---
> RULES BRANCH: none
160c160
< INCOMPLETE: none
---
> INCOMPLETE: 143 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
```
`diff build head`:
```
154d153
<   origin/daily-fixes/2026-12-09: items 143; merges cleanly; last commit 2026-12-10 (0 days)
160c159
< INCOMPLETE: 143 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))
---
> INCOMPLETE: none
```
`grep -c 'not checked'`: 2 at 4cbe362, 2 at 2f41b19, 2 at c9708f6, and 2 at origin/main bf2b5e8 (the same `LOG TIME:` / `LOG BATCH:` lines, F-1):
```
LOG TIME: none (not checked: 048: built before 045's --log rule reached main; times typed by hand, not recoverable (item 049))
LOG BATCH: none (not checked: 083: six lines written in one batch at 10:15 after the build (commit cfc0634 10:15:48); real times not recoverable (item 086)); not computable: 048: ...
```

Mutants: my own runs of `scripts/mutants.py` at c9708f6, which holds both the build and its 05, using 04's selection. Rows a1-a5 are 04's. I added i3a-i3c (other key words) and p1-p2 (placement: a blank line above the template line, and T143_I2 moved to its own line). There are three calls of at most 4 rows each, under `ulimit -v 3000000`. Item-107 check for the pyc dir used:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-143-r1-uega28l3/pyc-kmdurvku python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /home/claude/scratch/i3-143-r1-uega28l3/pyc-kmdurvku
```
Run 1 (00:05:51 to 00:06:02 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/home/claude/scratch/i3-143-r1-uega28l3/pyc-kmdurvku python3 scripts/mutants.py --ref c9708f6e44780c2672dc36b29295ae26ffa81b9f --rows /home/claude/scratch/i3-143-r1-uega28l3/rows-1.json --paths tests/test_pipeline_check.py -k "t143 or item_071" --scratch /home/claude/scratch/i3-143-r1-uega28l3/mut1`
```
SCRATCH created /home/claude/scratch/i3-143-r1-uega28l3/mut1
REF c9708f6e44780c2672dc36b29295ae26ffa81b9f = c9708f6e44780c2672dc36b29295ae26ffa81b9f
FILE .claude/agents/i2-builder.md sha256 d9b652f27200579f3719e125bbb849e530dc5ccc69a434bfcc4ab1982f6d4506 == c9708f6e4478:.claude/agents/i2-builder.md
FILE .claude/commands/run-item.md sha256 735deea5412a4e42fcf787021b43eb6aec47e3ec8868e47ced5c1b7fc1177fb0 == c9708f6e4478:.claude/commands/run-item.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == c9708f6e4478:pyproject.toml
FILE templates/build-report.md sha256 de146842c6ce810af3d233a1e38e6026883a743802e44f82e390123d724f871c == c9708f6e4478:templates/build-report.md
FILE templates/verification.md sha256 d4e7eaa2bd7d4a5c6b53080976ab18fd27a65596e6abeda41a3349fb1e569190 == c9708f6e4478:templates/verification.md
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == c9708f6e4478:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 26d85fa803cc163185f59f0c6d2bd473a411c357c16a2c96f53293643c625957 == c9708f6e4478:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut1/tmpqqfc19gi/pyc-base-7fp6dw07
BASE exit 0 | 6 ids | c9708f6e4478 | 6 passed, 0 skipped
a1 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut1/tmpqqfc19gi/pyc-0-k9624hrb
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 d9b652f27200
a2 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut1/tmpqqfc19gi/pyc-1-7_5_63zx
    FAILED tests.test_pipeline_check::test_t143_run_item_line
RESTORED .claude/commands/run-item.md sha256 735deea5412a
a3 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut1/tmpqqfc19gi/pyc-2-3636uvw7
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/verification.md]
RESTORED templates/verification.md sha256 d4e7eaa2bd7d
a4 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut1/tmpqqfc19gi/pyc-3-jm584fo0
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/build-report.md]
RESTORED templates/build-report.md sha256 de146842c6ce
ROWS 4
exit 0
```

Mutant base: 6 ids at c9708f6e4478
Mutant rows: 4

| Runner id | File | Mutation | Outcome | Killed by |
|---|---|---|---|---|
| a1 | .claude/agents/i2-builder.md | "failing line identical at the parent commit" -> "failing line present at the parent commit" | KILLED 1 of 6 | test_t143_i2_text |
| a2 | .claude/commands/run-item.md | "(items 071, 143)" -> "(item 071)" | KILLED 1 of 6 | test_t143_run_item_line |
| a3 | templates/verification.md | drop "never copied from an earlier round; " | KILLED 1 of 6 | test_t143_template_line[templates/verification.md] |
| a4 | templates/build-report.md | drop "never copied from an earlier round; " | KILLED 1 of 6 | test_t143_template_line[templates/build-report.md] |

Run 2 (00:06:05 to 00:06:15 UTC): the same command with `--rows .../rows-2.json --scratch .../mut2`
```
SCRATCH created /home/claude/scratch/i3-143-r1-uega28l3/mut2
REF c9708f6e44780c2672dc36b29295ae26ffa81b9f = c9708f6e44780c2672dc36b29295ae26ffa81b9f
FILE .claude/agents/i2-builder.md sha256 d9b652f27200579f3719e125bbb849e530dc5ccc69a434bfcc4ab1982f6d4506 == c9708f6e4478:.claude/agents/i2-builder.md
FILE .claude/commands/run-item.md sha256 735deea5412a4e42fcf787021b43eb6aec47e3ec8868e47ced5c1b7fc1177fb0 == c9708f6e4478:.claude/commands/run-item.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == c9708f6e4478:pyproject.toml
FILE templates/verification.md sha256 d4e7eaa2bd7d4a5c6b53080976ab18fd27a65596e6abeda41a3349fb1e569190 == c9708f6e4478:templates/verification.md
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == c9708f6e4478:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 26d85fa803cc163185f59f0c6d2bd473a411c357c16a2c96f53293643c625957 == c9708f6e4478:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut2/tmp6326b7c5/pyc-base-tjh0gubj
BASE exit 0 | 6 ids | c9708f6e4478 | 6 passed, 0 skipped
a5 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut2/tmp6326b7c5/pyc-0-9qcpyoj_
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 d9b652f27200
i3a KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut2/tmp6326b7c5/pyc-1-pv5659n1
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 d9b652f27200
i3b KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut2/tmp6326b7c5/pyc-2-673oi_bd
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/verification.md]
RESTORED templates/verification.md sha256 d4e7eaa2bd7d
i3c KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut2/tmp6326b7c5/pyc-3-ll21l431
    FAILED tests.test_pipeline_check::test_t143_run_item_line
RESTORED .claude/commands/run-item.md sha256 735deea5412a
ROWS 4
exit 0
```

Mutant base: 6 ids at c9708f6e4478
Mutant rows: 4

| Runner id | File | Mutation | Outcome | Killed by |
|---|---|---|---|---|
| a5 | .claude/agents/i2-builder.md | "and no line is covered by it" -> "and only the item-071 clause applies" | KILLED 1 of 6 | test_t143_i2_text |
| i3a | .claude/agents/i2-builder.md | "the build commit's first parent (`<build sha>^`)" -> "the S0 commit" | KILLED 1 of 6 | test_t143_i2_text |
| i3b | templates/verification.md | "each round's" -> "the first round's" | KILLED 1 of 6 | test_t143_template_line[templates/verification.md] |
| i3c | .claude/commands/run-item.md | S0 baseline clause -> "so any failure at S0 is a reason to stop" | KILLED 1 of 6 | test_t143_run_item_line |

Run 3 (00:06:24 to 00:06:30 UTC): the same command with `--rows .../rows-3.json --scratch .../mut3`
```
SCRATCH created /home/claude/scratch/i3-143-r1-uega28l3/mut3
REF c9708f6e44780c2672dc36b29295ae26ffa81b9f = c9708f6e44780c2672dc36b29295ae26ffa81b9f
FILE .claude/agents/i2-builder.md sha256 d9b652f27200579f3719e125bbb849e530dc5ccc69a434bfcc4ab1982f6d4506 == c9708f6e4478:.claude/agents/i2-builder.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == c9708f6e4478:pyproject.toml
FILE templates/build-report.md sha256 de146842c6ce810af3d233a1e38e6026883a743802e44f82e390123d724f871c == c9708f6e4478:templates/build-report.md
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == c9708f6e4478:tests/conftest.py
FILE tests/test_pipeline_check.py sha256 26d85fa803cc163185f59f0c6d2bd473a411c357c16a2c96f53293643c625957 == c9708f6e4478:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py -k t143 or item_071
ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut3/tmpfvvh848e/pyc-base-gae4l5v_
BASE exit 0 | 6 ids | c9708f6e4478 | 6 passed, 0 skipped
p1 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut3/tmpfvvh848e/pyc-0-90q84fze
    FAILED tests.test_pipeline_check::test_t143_template_line[templates/build-report.md]
RESTORED templates/build-report.md sha256 de146842c6ce
p2 KILLED | 1 failed of 6 ids | ENV True /home/claude/scratch/i3-143-r1-uega28l3/mut3/tmpfvvh848e/pyc-1-rw0va6hu
    FAILED tests.test_pipeline_check::test_t143_i2_text
RESTORED .claude/agents/i2-builder.md sha256 d9b652f27200
ROWS 2
exit 0
```

Mutant base: 6 ids at c9708f6e4478
Mutant rows: 2

| Runner id | File | Mutation | Outcome | Killed by |
|---|---|---|---|---|
| p1 | templates/build-report.md | blank line inserted above the T143_TPL line | KILLED 1 of 6 | test_t143_template_line[templates/build-report.md] |
| p2 | .claude/agents/i2-builder.md | T143_I2 moved to its own line | KILLED 1 of 6 | test_t143_i2_text |

All 10 rows were KILLED and none survived. The pins hold the text. They cannot see F-1, which is about what the text means, not whether it is there. `git status --porcelain` in the main checkout printed nothing after the runs.

Step 3 (BUG checks): not a BUG item (Type: EFFICIENCY), so there is no fix/guardrail pair and no RI-002 default re-insertion. No code classifies text by substring (RI-012/item 059: "identical" is whole-line equality, and no code was added). No simulator or replay (item 062). No rule of 001 changed. The pipeline-rule change has the person's OK (request.md L20).

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 4cbe362 c9708f6` lists only .claude/agents/i2-builder.md, .claude/commands/run-item.md, templates/build-report.md, templates/verification.md, tests/test_pipeline_check.py, work/143/05-build-report.md and logs/implementation/2026-12-10.md; no TRIGGER file, TRIGGER_DIR or data/real/ change)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-017, RI-002, RI-006, RI-007, RI-010, RI-015, RI-016 (what each one covers is listed below)
- RI-001 (ESCALATED): **an occurrence shape here (F-1).** A condition (`not checked` lines) was written into a rule without anyone counting how many check_pipeline outputs meet it. Measured: every output does (2 lines each, at 4 commits and in 8 past 05s), so the approved clause can never apply. It was caught before merge, so A1 judges whether it counts as an occurrence or a near miss. The placement counts (1 item-122 line per template) and the suite count (1888 = 1884 + 4) hold.
- RI-014 (OPEN): full clone, so no `not checked` from depth. F-1 is partly this entry's subject: the rule mixes depth-related `not checked` lines with permanent info notes that happen to use the same words.
- RI-017 (OPEN): no `<!--` or `-->` added (the diff, read whole). Backticks are even (12/8/10). tests/test_md_comments.py passed in my suite run.
- RI-002 (GUARDED): the C1 intent (no output → nothing covered) is right. Its condition is what is wrong (F-1). No value is defaulted.
- RI-006 / RI-016 / RI-015: every `Mutant base:` / `Mutant rows:` above is copied from the fenced BASE/ROWS lines of my own runs at c9708f6, the commit holding build + 05. The item-107 env line is pasted above the runs, and each runner row shows `ENV True <pyc dir>`.
- RI-007: code committed with its 05 (2f41b19). `UNTRACKED CHANGE: none` at head.
- RI-010: the parent duty has its 05 field and I2 filled it. F-2 is a gap in how the result was reported, not a missing step.
- RI-003, 004, 005, 008, 009, 011, 012, 013, 018: not touched (no calendar, worked example, threshold, Python-version, branch-diff, text-matching code, realtest or BASELINE_EXCLUDE change).

## Pipeline line (step 2)
check_pipeline line: `143: I3 FAIL (FULL; sent back to I1 I2, needs a later PASS round in 06 (item 071))`
The same run (00:12 UTC, exit 1) prints `I3 FAIL: 122, 143`, `INCOMPLETE: none`, `SKIPPED: none`, `STASH: none`, `UNTRACKED CHANGE: none`; LOG TIME and LOG BATCH do not name 143. The FAIL line is expected in a FAIL round.

## Sent back / sent to Audit
FAIL, round 1. No 07 is written. Sent back to I1 and I2:
1. I1 (F-1): reword the C1 condition in T143_I2 ("or it prints `not checked` lines") so that the permanent `LOG TIME: none (not checked: 048 ...)` / `LOG BATCH: none (not checked: 083 ...)` lines do not void the parent-commit clause. Name only the not-computed git cases (shallow / single-branch, run-item.md L12-L13). Give a computed count in 04 (outputs that meet the condition / outputs measured, e.g. the 4 commits above and 05s 130-148). Update the test constant and mutant a5's anchor to match. If the new wording is judged a change in substance, get the person's OK first.
2. I2 (F-2): rebuild with 04's corrected T143_I2, and redo the step 7 classification under the new wording. Any reading of a rule that departs from its letter goes under "Deviations from plan", never into "Otherwise none".
Everything else checked holds and need not change: T143_RUN, T143_TPL, placement, the tests, the 10 mutant rows killed, suite 1888 = 1884 + 4, and the classification of the other lines.
