# 06 Verification - 128
Verdict: PASS (round 1; earlier rounds: none)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-128-r1-8p3y9rhv

Head verified: 22c4983 (I2's build). Branch HEAD is db1426a. The only commit after the build is 127's A1 commit, and it touches only `logs/audit/2026-11-30-127.md` and `work/127/07-audit-task.md`, so `git diff --stat 22c4983 HEAD` lists no file of this item. Worktrees, all made with `git worktree add --detach` inside the scratch dir: `head` (22c4983, full suite), `base` (9640c77, BASE and base probe) and `mut` (22c4983, mutants). The pyc dir is `pyc-ilq7__jk` inside the scratch dir. Before the mutants ran, `sha256sum` of both built files in `mut/` equalled those in `head/` (i2-builder.md 8c08d279..., tests e29aa1e9...). The runner also restores both files with `git checkout 22c4983 --` before every row and asserts an empty `git status`. I did not run `git stash`. I ran no tests in the main checkout and edited nothing there except this file. git 2.43.0, GNU env (coreutils) 9.4.

## I1 audit (plan vs research)
- 03 is READY. I re-ran check_handoff (PASS, 66 rows -> 52 / 14 / 0), and it matches 03's totals line.
- 04 keeps R3's design: R1 o1 plus the two R2 additions (the `env -u GIT_LITERAL_PATHSPECS` prefix, and subfolder ids that also edit work/ and logs/). The Rule trace has every map step 1-5, every Missing-inputs row and Self-check rows 1-13. Two rows are DROPPED as tests, each with a reason:
  - env without `-u`: fails closed with exit 125 (sourced: man7 env(1)).
  - git without top/exclude magic: `parse_short_magic` dies (03 row 81).
  Both reasons are sound. Neither drop leaves a false 0 with `git exit 0`.
- C1-C3 are sourced or derived:
  - C1 corrects 03 map step 3's base expectation (only 2 of the 3 new ids would fail). From `work/`, the old `.` selects work/ and `:!work` there means work/work, so the count is 1. `[literal-pathspecs-env]` fails at the base per 03's own P7 (4). I measured both (C1-old-work = 1, P7 = 4, below), so the correction is right.
  - C2 limits m4 to the string `env -u GIT_LITERAL_PATHSPECS git status`. This keeps the kill on `[literal-pathspecs-env]` and not on the text pin. It is correct: my m4 matched 2 + 1 occurrences, and only that id failed.
  - C3 makes cwd/env per-case locals that default to `repo` and `_git_env()`. It follows from map step 3 "existing 7 ids keep cwd=repo, _git_env()".
- Extra research 1-3 is info only. Each item cites a source (POSIX env, man7 env, git pathspec.c) or a Glob, and adds no test or rule.
- No unsourced additions.

## I2 audit (build vs plan)
I read `git diff 9640c77 22c4983 -- .claude tests` line by line against 04 Files 1 and 2:
- i2-builder.md step 4 (one line, L21):
  - "Every round, from the repo root, paste" became "Every round, paste".
  - Both commands are now `env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'`, one with `; echo "git exit $?"` and one with ` | grep -c .`.
  - The item-128 sentence is inserted right after "(item 123).", word for word as in 04.
  - L25 is untouched. This matches Files 1 bullets 1-4.
- tests:
  - (a) `LIST_CMD_123` is NEW, and `COUNT_CMD_123` is unchanged.
  - (b) The 3 asserts are as written, and "Item 128" is in the docstring.
  - (c) The 3 ids, each with want 2, sit in one shared branch (rm a/A, edit a/B, append to work/W and logs/L). `from-subdir` does mkdir `c` with cwd `repo/c`, `from-work-dir` uses cwd `repo/work`, and `literal-pathspecs-env` uses env `{**_git_env(), "GIT_LITERAL_PATHSPECS": "1"}`. `cwd`/`env` default before the if-chain, and both `subprocess.run` calls use `cwd=cwd, env=env`. The docstring names 128 05 S1 rows P1b, P1c and P8.
  - `test_count_command_fails_closed` is unchanged. This matches Files 2 (a)-(c).
- No other file changed outside work/ and logs/: `git diff --stat 9640c77 22c4983 -- ':/' ':!/work' ':!/logs'` lists the 2 files (2 +-, 38 ++++---), and so does 05's step-4 count of 2.
- T2 re-done (`grep -cF`, `git show` base 9640c77 vs head 22c4983). Identical to 05:
```
[-- . ':!work' ':!logs'] base=1 head=0
[Every round, from the repo root, paste] base=1 head=0
[from the repo root] base=2 head=1
[env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"] base=0 head=1
[env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .] base=0 head=1
[(item 128)] base=0 head=1
```
- Grep outside work/ and logs/ for `:!work|:!/work`: there are only 3 hits, i2 L21, tests L3475 (`LIST_CMD_123`) and tests L3495 (the negative pin). No other agent, command or template carries the old command.
- Connectivity re-done:
  - The new sentence is pinned by `test_zero_count_rule_texts` (m9 kills it).
  - The commands are pinned by `LIST_CMD_123 + '; echo "git exit $?"' in text` and `text.count(COUNT_CMD_123) == 1` (m8, m10 kill them).
  - The constants are run by the 10 count ids and the 2 fails-closed ids.
  - Every branch of the case chain sets cwd/env or raises.
  - I ran the NEW listing from `head/work` (a subfolder) in my clean head worktree: no path, `git exit 0`, as expected.
- Missing-data grep (05): no ccbot/ file changed (`git diff --stat 9640c77 22c4983 -- ccbot/` is empty), so the 38 hits all predate this item. The reason is right.
- Deviation 1 (P5), judged. 03 predicted P5 as "2 or a git error". It was a labelled prediction (03 row 96, UNSUPPORTED, "Mutant m6 is measured and recorded, with no kill required"). No `want`, gate value or Self-check row 1-3 rests on it. I measured it myself on a fresh hand-built `_count_repo` shape (script `s1.sh` in the scratch dir):
```
P5 | cwd=c | env=X=1 | git exit 0 | count 0
P5-root | cwd=. | env=X=1 |  D a/A  M a/B git exit 0 | count 2
P5-work | cwd=work | env=X=1 | git exit 0 | count 0
P5-a | cwd=a | env=X=1 |  D a/A  M a/B git exit 0 | count 2
excl-only-c | cwd=c | env=X=1 |  D a/A  M a/B git exit 0 | count 2
```
  So with exclude elements next to it, a bare `:` acts like `.` (the cwd). It is not "no pathspec": the exclude-only list (`excl-only-c`, no `:` element) does give the whole tree. 03 read F12/F13 as making m6 a possible EQUIVALENT, and that reading is wrong for this combined form. The result only makes the tests stronger: m6 is killed by the 2 subfolder ids, and it passes the root-cwd ids as P5-root predicts. I2 recorded the deviation and did not send it back, which follows 04's "Info rows" rule. It does not change the build. I accept it. For A1: 03 row 96 and 04's m6 line ("EQUIVALENT if it survives") are now contradicted by measurement, and future items should not cite them.
- Deviation 2 (build base 9640c77, not fdeaf6a/217bdf5): 9640c77 differs from fdeaf6a only in work/126. Accepted.
- Grep reasons and S1 in 05: I re-measured every S1 row except the 7 root shapes (those are re-asserted by the 7 unchanged ids, which pass at head). All my values equal 05's: P1 2, P1b 2, P1c 2, P2 0, P3 3, P4 4, P5 0, P6 0, P7 4, P8 2, C1-old-work 1, old-c 0.

## Tests re-run (output)
Env guard (item 107):
```
True /tmp/claude-0/-home-claude/321759c3-6a12-5860-9f20-364b8785dce7/scratchpad/i3-128-r1-8p3y9rhv/pyc-ilq7__jk
```
T3 targeted, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py -k "zero_count or count_command"`:
```
== base
...........                                                              [100%]
11 passed, 713 deselected in 1.56s
== head
..............                                                           [100%]
14 passed, 713 deselected in 1.86s
```
Base probe (worktree `base/`: head's tests file with `LIST_CMD_123` set back to OLD, base i2 text; restored with `git checkout HEAD -- tests/test_pipeline_check.py`, then `git status --porcelain` printed nothing). The guardrail catches the original false count: from `c/` it is 0, from `work/` 1 and under the env variable 4, where 2 is right:
```
__________________________ test_zero_count_rule_texts __________________________
E       assert ('from any folder in the checkout' in '---\nname: i2-builder\ndescription: Implementation team, step 2. Builds the changes in the build plan and makes sure ...pts/commit_step.py <ID> "<subject>" <paths>...` (run-item.md, item 091): it commits only this item\'s own log lines.\n')
__________ test_count_command_counts_deletes_and_renames[from-subdir] __________
E       assert '0\n' == '2\n'
_________ test_count_command_counts_deletes_and_renames[from-work-dir] _________
E       assert '1\n' == '2\n'
_____ test_count_command_counts_deletes_and_renames[literal-pathspecs-env] _____
E       assert '4\n' == '2\n'
4 failed, 10 passed, 713 deselected in 6.79s
```
Full suite at head (worktree `head/`, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q -p no:cacheprovider -rs`), tail:
```
SKIPPED [1] tests/test_calendar.py:110: could not import 'exchange_calendars': No module named 'exchange_calendars'
1 failed, 1321 passed, 1 skipped in 221.64s (0:03:41)
```
- The suite matches 05's head counts (1 failed, 1321 passed, 1 skipped), and the base is 1318 passed + 3.
- The one failure is `test_repo_pipeline_has_no_skipped_items`. Its assertion text has `122: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))`, `I3 FAIL: 122`, `A1 FAIL: none`, `INCOMPLETE: none` and `SKIPPED: none`. That is the item-071 exception, so it is expected.
- `tests/test_safety.py::test_every_py_compiles_on_oldest_python` passed (1 passed). It ran with python3.11: python3.10 is not on PATH, and python3.11 (/usr/bin/python3.11) is.
- `python3.11 -m py_compile tests/test_pipeline_check.py` exited 0. That command ran without the env guard and wrote one `cpython-311.pyc` into `head/tests/__pycache__`. It was not a mutant run, and I deleted that `__pycache__` afterwards. The pyc dir was not touched.

check_handoff (`python3 scripts/check_handoff.py 128`):
```
sources count (unique URLs in 01-research.md): 4
fact-check rows: 66
totals line: 66 rows -> 52 as-is, 14 fixed, 0 removed
PASS
```
exit 0.

Mutants. My runner is `mutants.py` in the scratch dir, run in worktree `mut/` at 22c4983 under the env guard above. BASE is the unmutated head. It exits 0, and every row must collect the same 14 ids. A kill counts only for ids that pass in BASE (RI-016). Each edit asserts its exact occurrence count before writing. m1-m7 are 04's set. m1-m4 and m6 edit both i2 commands plus `LIST_CMD_123`, and m4 is limited to the C2 scope. I added three text-only mutants: m8 (`':/'` to `.` in the listing command only), m9 (the item-128 sentence deleted) and m10 (`env -u GIT_LITERAL_PATHSPECS ` dropped from the count command only).
```
BASE | exit 0 | collected 14 | 14 passed, 713 deselected in 1.66s | failed 0: -
m1 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 1.99s | failed 2: counts[from-subdir], counts[from-work-dir] | KILLED
m2 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 1.87s | failed 2: counts[from-subdir], counts[from-work-dir] | KILLED
m3 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 1.90s | failed 2: counts[from-subdir], counts[from-work-dir] | KILLED
m4 | exit 1 | collected 14 (same ids) | 1 failed, 13 passed, 713 deselected in 1.91s | failed 1: counts[literal-pathspecs-env] | KILLED
m5 | exit 1 | collected 14 (same ids) | 11 failed, 3 passed, 713 deselected in 2.55s | failed 11: counts[edit-work-logs-only], counts[from-subdir], counts[from-work-dir], counts[git-mv-copies-config], counts[git-mv-edit], counts[git-mv-from-work], counts[git-rm-edit], counts[literal-pathspecs-env], counts[mv-edit], counts[rm-edit], test_zero_count_rule_texts | KILLED
m6 | exit 1 | collected 14 (same ids) | 2 failed, 12 passed, 713 deselected in 1.79s | failed 2: counts[from-subdir], counts[from-work-dir] | KILLED
m7 | exit 1 | collected 14 (same ids) | 1 failed, 13 passed, 713 deselected in 1.62s | failed 1: test_zero_count_rule_texts | KILLED
m8 | exit 1 | collected 14 (same ids) | 1 failed, 13 passed, 713 deselected in 1.63s | failed 1: test_zero_count_rule_texts | KILLED
m9 | exit 1 | collected 14 (same ids) | 1 failed, 13 passed, 713 deselected in 1.59s | failed 1: test_zero_count_rule_texts | KILLED
m10 | exit 1 | collected 14 (same ids) | 11 failed, 3 passed, 713 deselected in 2.69s | failed 11: counts[edit-work-logs-only], counts[from-subdir], counts[from-work-dir], counts[git-mv-copies-config], counts[git-mv-edit], counts[git-mv-from-work], counts[git-rm-edit], counts[literal-pathspecs-env], counts[mv-edit], counts[rm-edit], test_zero_count_rule_texts | KILLED
ROWS 10
```
(`counts[...]` = `test_count_command_counts_deletes_and_renames[...]`.)

Mutant rows: 10

| Mutant | Edit | Expected (04 / I3) | Failed vs BASE | Result |
|---|---|---|---|---|
| m1 | `':/'` to `.` (2 commands + LIST) | `[from-subdir]`, `[from-work-dir]` | same 2 | killed |
| m2 | `':!/work'` to `':!work'` | `[from-subdir]`, `[from-work-dir]` | same 2 | killed |
| m3 | `':!/logs'` to `':!logs'` | `[from-subdir]`, `[from-work-dir]` | same 2 | killed |
| m4 | drop `env -u GIT_LITERAL_PATHSPECS ` (C2 scope) | `[literal-pathspecs-env]` | same 1 | killed |
| m5 | base step-4 line, text only | rule-texts + 10 count ids = 11 | same 11 | killed |
| m6 | `':/'` to `':'` | measured | `[from-subdir]`, `[from-work-dir]` | killed |
| m7 | "from the repo root, " put back, text only | `test_zero_count_rule_texts` | same 1 | killed |
| m8 | listing command only, `':/'` to `.`, text only | `test_zero_count_rule_texts` | same 1 | killed |
| m9 | item-128 sentence deleted, text only | `test_zero_count_rule_texts` | same 1 | killed |
| m10 | count command only, `env -u` dropped, text only | rule-texts + 10 count ids = 11 | same 11 | killed |

Every kill set for m1-m7 equals both 04's trace and 05's table. In 05, I2's own runner printed ROWS 7 for m1-m7, and all 7 were killed. My m1-m7 failed the same ids.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 9640c77 22c4983 -- ':/' ':!/work' ':!/logs'`: `.claude/agents/i2-builder.md`, `tests/test_pipeline_check.py`; no ccbot/, config/ or data/ file, and nothing in TRIGGER or TRIGGER_DIRS)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-002, RI-004, RI-005, RI-006, RI-007, RI-008, RI-009, RI-010, RI-012, RI-015
- RI-001 (ESCALATED): I re-ran the feasibility measurement. The filter lists 2 of 4 changed paths from root, `c/` and `work/` (P1, P1b, P1c = 2, plus P8 = 2 under the env variable). The tests' wants (2, 2, 2) equal these measured values, and 04's Guardrail line cites the same 2 of 4.
- RI-014 (OPEN): there is no history or clone-depth path. The fixtures `git init` their own repo, and so does my s1.sh.
- RI-016 (OPEN): the BASE row exits 0 with 14 ids, and every row collects the same 14. The worktree files' sha256 equals head's, and every row is restored with an empty status check.
- RI-002 (GUARDED): the false 0/1/4 with `git exit 0` from the wrong cwd or env is shown failing at the base (probe above) and caught at head. git/env failures still exit ≠ 0 (`[no-git]`, `[unknown-option]` pass in the full suite).
- RI-004 / RI-005: the wants were re-derived (4 changed − 2 excluded = 2) and re-measured.
- RI-006: `Mutant rows: 10` is copied from my runner's fenced `ROWS 10`. 05's figure is quoted in prose only. The file count comes from git diff --stat.
- RI-007: Scope is FULL. 01-05 exist, and they were committed before 06.
- RI-008: the compile test passed on python3.11 (python3.10 is absent).
- RI-009: I worked only in my own scratch worktrees, with no `git stash` and no edits to the main checkout.
- RI-010: every new clause has a behaviour or text pin, and m7-m10 kill each one.
- RI-012: no code classifies text here. The text pins use exact phrases, and the negative pin is the full "Every round, from the repo root, paste", not a bare substring. L25's "run from the repo root" is still present (head count 1), which shows the pin is not over-broad.
- RI-015: the env line is pasted above, and every pytest run used both variables. The one unguarded command (py_compile) is named above.
- Not applicable: RI-003 (calendar), RI-011 (branch diff), RI-013 (no realtest change).

## Pipeline line (step 2)
check_pipeline line: `128: awaiting A1 (FULL)`

## Sent back / sent to Audit
Sent to Audit: `work/128/07-audit-task.md`. Nothing goes back to I1 or I2. For R3/A1 (info, not a defect of this build): 03 Holes row 96's possible EQUIVALENT for `':'` is wrong for this combined form (P5 measured 0 from `c/`/`work/`).
