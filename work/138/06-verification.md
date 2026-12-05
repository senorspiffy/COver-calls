# 06 Verification - 138
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa

Branch daily-fixes/2026-11-30 (rules branch). `.claude/agents/i3-verifier.md` and `.claude/commands/run-item.md` read in this checkout at 98c1694. `<scratch>` = the Scratch dir above. Runs were made in my own detached worktrees inside it (`git worktree add --detach`): `<scratch>/wt` at head 98c16943bcef (build 593f5a2 + full 05 + I2 log line; `git diff --stat 593f5a2 98c1694` lists only logs/implementation/2026-12-01.md, work/137/06, work/137/07 and work/138/05) and `<scratch>/wt-base` at df2bab4 (the commit I2's S0 ran on; check_pipeline only). Pyc dirs, made by the same mkdtemp command with prefix `pyc-` inside `<scratch>`: `pyc-98qe5z0g` (full suite, check_handoff, check_pipeline, py_compile) and `pyc-3p93uoyi` (mutant run and M1-M5). Mutant scratch: `<scratch>/mut-5xpd9tp0`. Nothing was run in the main checkout except read-only git commands, check_pipeline.py `--log`/report and commit_step.py.

Slip (RI-015 class, recorded): at 01:14:15 UTC I ran `python3 scripts/mutants.py --help` in `<scratch>/wt` without the guard. It wrote `<scratch>/wt/scripts/__pycache__/probe_guardrails.cpython-313.pyc` (mutants.py L39 loads probe_guardrails.py; `ls -la --time-style=full-iso` showed it dated 01:14:15.60). I deleted that dir and made a new pyc dir (`pyc-3p93uoyi`) for the mutant run, as the agent rule says. The full suite already running in `wt` had `PYTHONPYCACHEPREFIX` set, so it reads and writes bytecode only under its prefix, not in-tree. The mutant runner builds its own worktree of the ref, so it never saw the file.

## I1 audit (plan vs research)
- 04 Files 1-5 carry 03 map steps 2-5 one to one (Rule trace, 23 rows, each checked against 03's map and its Missing inputs table). Files 2-5 are 03's text exactly: 04's template line equals 03's step 3 line, and 04 says to use 03's step 4 code as is.
- Change C1 (the only text change vs 03): 03's step 2 tail "sets the guard as `-B -X pycache_prefix=<pyc dir>`" became "keeps both variables on the command (child processes started without the flag still read them), adds `-B -X pycache_prefix=<pyc dir>`". It is sourced: Python docs (`-I` implies `-E`; the variables are equivalent to `-B` / `-X pycache_prefix`), cpython gh-106723 and bpo-34812 (flags are not passed to a plain `subprocess` child), and the repo's own RI-015 near miss (logs/recurring-issues.md L171, the child check_pipeline ignored the parent's `-B`). 04 made C1 measurable (M4, M5) with a stop rule back to I1. My own M4/M5 (below) confirm it: under `-I -B -X`, a child gets the guard only from the variables.
- C2 (mutant T4 re-anchored, T5 added) follows from C1; both anchors are in the C1 text only.
- No unsourced addition. D7 (new template field) is DROPPED with a reason (not asked in request L7-L9). The absent-case test for an unquoted env fact is DROPPED with the reason that no code reads task messages; it is Limit 1. Both are fair: the request asks for rule text and a text pin only (request L18).
- No rule the person follows (001) changes: no ccbot/, config/ or scripts/ file.

## I2 audit (build vs plan)
Line-by-line check (python3 -I -B on `<scratch>/wt`, extracting 04's fenced blocks):
```
04 env lines 1 in run-item count 1 is last line True blank before True
build-report L13 == 04 line True
verification L11 == 04 line + tail True
ENV_FACT_RULE == 04 True
```
- run-item.md: one blank line plus the 04 line as the new last line; no other line changed (`git diff 4a5ff0e 593f5a2 -- .claude` is +2 lines).
- Templates: one line each, only the leading clause replaced; verification.md keeps its 05-BASE tail. HTML comment-open marker counts (`grep -c` of the 4-char opener) unchanged (build-report 1, verification 2, run-item 0, same at 4a5ff0e), so no comment marker moved (RI-017).
- tests/test_pipeline_check.py: MB_SENTENCE = 03 step 4 value; MB_SENTENCE_OLD, MB_COMMIT, MB_RUNNER as in 03; ENV_FACT_RULE equals 04's C1 line character for character (check above). The 3 tests are 03's code verbatim, placed after test_mutant_base_agent_texts. tests/test_mutants.py: test_ref_is_required verbatim.
- Out-of-scope paths: `git diff --stat 4a5ff0e 98c1694 -- ccbot/ config/ scripts/ data/` printed nothing.
- Connectivity: every new constant is read by a test (MB_SENTENCE_OLD by old_text_gone, MB_COMMIT/MB_RUNNER by sentence_matches_agent, ENV_FACT_RULE by env_fact_rule_in_run_item, new MB_SENTENCE by the existing template_lines test). The mutant run below shows each new test is collected (BASE 46 ids, 05's selection before the edit was 38) and each kills at least one row.
- Grep reasons in 05 re-checked in `<scratch>/wt`: missing-data grep on ccbot/ -> `38` (same; no ccbot/ change). `grep -n TODO` on the 3 rule files -> only build-report.md L8 (the checklist text, pre-existing). `git diff 4a5ff0e 593f5a2 -- tests/ | grep -c "^+.*TODO"` -> `0`.
- Old phrase: `grep -rn "committed build sha" templates/ .claude/; echo "grep exit $?"` -> `grep exit 1`; per file (the 5 scoped files) `grep -c` -> 0, 0, 0, 0, 0; `grep -rlc "committed build sha" tests/` -> `tests/test_pipeline_check.py` only (MB_SENTENCE_OLD).

Deviation 1 (S0 stop rule), judged: accepted, not a send-back. 03/04 say "If S0 has a failure, stop and report". The rule's purpose (03 Missing inputs row "S0 ... other items move the branch") is a known base for "S0 + 8 passed, no new failure". The one S0 failure is the repo-state test `test_repo_pipeline_has_no_skipped_items`, and its lines are branch state that no file of 138 can change. I re-ran check_pipeline in `<scratch>/wt-base` at df2bab4 (I2's S0 commit) and got the same three lines before any 138 file existed:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-98qe5z0g python3 scripts/check_pipeline.py   # in <scratch>/wt-base, df2bab4, exit 1
I3 FAIL: 122
A1 FAIL: none
LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)
INCOMPLETE: none
UNTRACKED CHANGE: ab4effa .claude/agents/a1-auditor.md .claude/agents/i2-builder.md .claude/agents/i3-verifier.md scripts/check_pipeline.py scripts/mutants.py templates/build-report.md templates/verification.md tests/test_mutants.py tests/test_pipeline_check.py (item 053: code, config, tests or [line cut at 300 chars by my grep]
STASH: none
SKIPPED: none
```
(It also printed `RULES BRANCH: origin/daily-fixes/2026-11-30 changes ...` there, only because origin is now at 98c1694, ahead of the old df2bab4 checkout; at head, `git merge-base --is-ancestor origin/daily-fixes/2026-11-30 98c1694` is true and `git branch -r --no-merged 98c1694` lists only origin/claude/project-thread-f64g3k and origin/daily-fixes/2026-11-26.)
I2 stated the deviation, pasted the failing lines, and the base comparison it needed still holds (same single failed test at head, + 8 passed). 137 passed I3 with the same three lines. But the i2-builder item-071 exception names only `I3 FAIL:` / `A1 FAIL:` lines, not `LOOP LIMIT:` or `UNTRACKED CHANGE:`, and I2 continued instead of stopping as 03/04 literally say. Follow-up 1 asks for the rule to say this outright.

Deviation 2 (file count taken after the commit, re-derived in a worktree reset to the parent) and Deviation 3 (M5 line order, due to `-I` ignoring PYTHONUNBUFFERED in the parent) are accepted: the count 5 matches `git diff --stat 4a5ff0e 593f5a2` minus work/138/05, and my own M5 with labels and `env -u PYTHONUNBUFFERED` gives parent `True <pyc dir>`, child `False None`.

## Tests re-run (output)
Environment facts (the item's new rule form; each with command, UTC time and whole output; `<pyc dir>` = `<scratch>/pyc-3p93uoyi`). Run in `<scratch>` at 01:15:21 UTC:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'   # M1
False None
exit 0
$ python3 -I -B -X pycache_prefix=<pyc dir> -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'   # M2
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/pyc-3p93uoyi
exit 0
$ python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"   # M3a
6.0.1 /usr/lib/python3/dist-packages/yaml/__init__.py
exit 0
$ python3 -c "import yaml; print(yaml.__version__, yaml.__file__)"   # M3b
6.0.3 /root/.local/lib/python3.13/site-packages/yaml/__init__.py
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -B -X pycache_prefix=<pyc dir> -c 'import subprocess, sys; print("parent", sys.dont_write_bytecode, sys.pycache_prefix, flush=True); subprocess.run([sys.executable, "-c", "import sys; print(\"child\", sys.dont_write_bytecode, sys.pycache_prefix)"], check=True)'   # M4
parent True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/pyc-3p93uoyi
child True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/pyc-3p93uoyi
exit 0
$ env | grep '^PYTHON'   # M5
PYTHONUNBUFFERED=1
$ env -u PYTHONUNBUFFERED python3 -I -B -X pycache_prefix=<pyc dir> -c '<same labelled code as M4>'
parent True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/pyc-3p93uoyi
child False None
exit 0
```
M1 `False None`, M2 `True <pyc dir>`, M4 child `True <pyc dir>`, M5 child `False None`: as 04 predicts; C1's clause holds. M3 matches 05 and A1's values in request L11.

check_handoff (03 exists), in `<scratch>/wt`, 01:15:22 UTC:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-98qe5z0g python3 scripts/check_handoff.py 138
sources count (unique URLs in 01-research.md): 7
fact-check rows: 68
totals line: 68 rows -> 59 as-is, 5 fixed, 4 removed
PASS
exit 0
```

Python 3.10/3.11 (items 027, 032), 01:15:55 UTC:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-98qe5z0g python3.11 -m py_compile tests/test_pipeline_check.py tests/test_mutants.py
py_compile exit 0
$ which python3.10; echo "which exit $?"
which exit 1
$ python3 --version
Python 3.13.18
```
python3.10 is not on PATH; python3.11 is (`/usr/bin/python3.11`), so `test_every_py_compiles_on_oldest_python` runs with 3.11 in the full suite below.

Full suite at head 98c16943bcef in `<scratch>/wt` (started 01:14:01 UTC, ended 01:19:03 UTC):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-98qe5z0g python3 -m pytest -q -p no:cacheprovider
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1574 passed, 1 skipped in 300.74s (0:05:00)
exit 1
```
Same as 05's build-commit suite: 1574 passed (S0 1566 + 8), 1 skipped, the same single failed test. Its `^E` state lines are `I3 FAIL: 122`, `LOOP LIMIT: 122 (...)` and `UNTRACKED CHANGE: ab4effa ...`, identical to the df2bab4 check above; `INCOMPLETE: none`, `SKIPPED: none`, and 138 shows `in progress (FULL: next 06)`. No new failure. After the suite, `git status --short --ignored` in `<scratch>/wt` printed nothing and `find . -name '*.pyc' -not -path './.git/*' | wc -l` printed `0`.

Mutants: my own run at head 98c16943bcef, which holds the build (593f5a2) and its finished 05 (98c1694). rows.json was taken from 04's fenced json block by `json.loads` (5 rows: T1-T5). 01:14:35 to 01:15:11 UTC. Bytecode check line (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/pyc-3p93uoyi python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/pyc-3p93uoyi
```
Command: `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-3p93uoyi python3 scripts/mutants.py --ref 98c16943bcef14727a30f8919611398b1accd6eb --rows <scratch>/rows.json --paths tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required" --scratch <scratch>/mut-5xpd9tp0`

Mutant base: 46 ids at 98c16943bcef
Mutant rows: 5

| Row | File | Predicted failed set (04) | Got | Verdict |
|---|---|---|---|---|
| T1 | templates/build-report.md | template_lines[build-report], old_text_gone[build-report] | same 2 | KILLED |
| T2 | .claude/commands/run-item.md | env_fact_rule_in_run_item | same 1 | KILLED |
| T3 | templates/verification.md | template_lines[verification] | same 1 | KILLED |
| T4 | .claude/commands/run-item.md | env_fact_rule_in_run_item | same 1 | KILLED |
| T5 | .claude/commands/run-item.md | env_fact_rule_in_run_item | same 1 | KILLED |

```
REF 98c16943bcef14727a30f8919611398b1accd6eb = 98c16943bcef14727a30f8919611398b1accd6eb
FILE .claude/commands/run-item.md sha256 22f549598cef9fe23ce531b34782d11c77075b87902c0e39b047307a98b2e936 == 98c16943bcef:.claude/commands/run-item.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 98c16943bcef:pyproject.toml
FILE templates/build-report.md sha256 b2d32e7becabd44c3ff0625673560fa198d6d0980d35697628a97ac8e06abd76 == 98c16943bcef:templates/build-report.md
FILE templates/verification.md sha256 7e4c6ff730d72f6a8dd5f3a3726ec89f78308ec2a2d66d42a65b26bf94bdba93 == 98c16943bcef:templates/verification.md
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 98c16943bcef:tests/conftest.py
FILE tests/test_mutants.py sha256 7f03dad75741d5ad3685927239f21c8a788ac65b9b43305a65ab6794a2edcc8d == 98c16943bcef:tests/test_mutants.py
FILE tests/test_pipeline_check.py sha256 0f87ef06df19d4f6f681ff98e82dfd30e087866e9bbfad0850a0a2ba42da121a == 98c16943bcef:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_mutants.py -k mutant_base or env_fact or ref_is_required
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/mut-5xpd9tp0/tmp7_2kmd_c/pyc-base-qmawz8x8
BASE exit 0 | 46 ids | 98c16943bcef | 46 passed, 0 skipped
T1 KILLED | 2 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/mut-5xpd9tp0/tmp7_2kmd_c/pyc-0-juoo1nzz
    FAILED tests.test_pipeline_check::test_mutant_base_old_text_gone[templates/build-report.md]
    FAILED tests.test_pipeline_check::test_mutant_base_template_lines[templates/build-report.md]
RESTORED templates/build-report.md sha256 b2d32e7becab
T2 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/mut-5xpd9tp0/tmp7_2kmd_c/pyc-1-ovi_u05t
    FAILED tests.test_pipeline_check::test_env_fact_rule_in_run_item
RESTORED .claude/commands/run-item.md sha256 22f549598cef
T3 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/mut-5xpd9tp0/tmp7_2kmd_c/pyc-2-m5bprvyo
    FAILED tests.test_pipeline_check::test_mutant_base_template_lines[templates/verification.md]
RESTORED templates/verification.md sha256 7e4c6ff730d7
T4 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/mut-5xpd9tp0/tmp7_2kmd_c/pyc-3-c5jljjkh
    FAILED tests.test_pipeline_check::test_env_fact_rule_in_run_item
RESTORED .claude/commands/run-item.md sha256 22f549598cef
T5 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i3-138-r1-1lkq22oa/mut-5xpd9tp0/tmp7_2kmd_c/pyc-4-s44an3gm
    FAILED tests.test_pipeline_check::test_env_fact_rule_in_run_item
RESTORED .claude/commands/run-item.md sha256 22f549598cef
ROWS 5
runner exit 0
```
runner exit 0. Every failed set is 04's prediction; no ANCHOR MISSING, no IDS CHANGED. The file sha256 values equal those in 05's run at 593f5a2 (05 build commit; the 5 build files did not change between 593f5a2 and 98c1694). In prose, 05's own run printed BASE exit 0 with 46 ids at 593f5a2c4ea1 and ROWS 5, the same as mine.

Compound checks (item 125): 04 says "Compound checks: none", so no conjuncts.py run.

BUG-only checks: not applicable (EFFICIENCY). RI-012 (text-match classifier needs a negative test): no code classifies an error or reply by text; the new tests are whole-line or whole-phrase counts on rule files. Item 062: no simulator or replay. Data-hole edges: no data window. Rule the person follows (001): unchanged.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 4a5ff0e 98c1694` files: .claude/commands/run-item.md, logs/implementation/2026-12-01.md, templates/build-report.md, templates/verification.md, tests/test_mutants.py, tests/test_pipeline_check.py, work/137/06-verification.md, work/137/07-audit-task.md, work/138/05-build-report.md; no TRIGGER or TRIGGER_DIRS file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (open or ESCALATED), plus RI-002, RI-007, RI-008, RI-012, RI-015.
- RI-001 (ESCALATED): no filter or window rule. Every count in 03/04 is a text count that a test pins and I measured (BASE 46 ids vs 38 before; old phrase 0 in the 5 scoped files; ENV_FACT_RULE count 1).
- RI-014 (OPEN): no git or clone-depth code path touched (no scripts/ change).
- RI-016 (OPEN): my mutants ran only through scripts/mutants.py `--ref 98c16943bcef`, a commit that holds build and 05. FILE sha256 == ref for every probed file, CLEAN 0 lines, BASE exit 0, 46 ids in every row, every kill a failed id that passed in BASE.
- RI-017 (OPEN): HTML comment-open counts in the two templates and run-item.md are the same at 4a5ff0e and head (1, 2, 0); comment-close counts are 1 and 2. The edited lines hold no comment marker. Side finding: my first draft of this 06 quoted the opener in inline code; check_pipeline's line reader took it as a real comment start and reported `138 (06 has no 'Mutant rows:' line (item 122); 06 has no 'Mutant base:' line (item 124))` until I reworded it (follow-up 3).
- RI-002 (GUARDED): M3 values printed by me, not copied; the rule labels an unquoted fact `(unverified)`.
- RI-007 (GUARDED): the code went in with the 05 draft (593f5a2); check_pipeline below shows no UNTRACKED CHANGE naming 593f5a2 or 98c1694.
- RI-008 (GUARDED): py_compile under python3.11 exit 0; python3.10 not on PATH (stated above).
- RI-012 (GUARDED): no text-matching classifier added; not applicable.
- RI-015 (GUARDED): every suite, probe and mutant command set both variables; my one unguarded `mutants.py --help` and the pyc it wrote are recorded at the top, removed, and the pyc dir replaced before the mutant run.

## Pipeline line (step 2)
check_pipeline line: `138: awaiting A1 (FULL)`

Run at 01:19:45 UTC in the main checkout with 06, 07 and my --log line written (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-98qe5z0g python3 scripts/check_pipeline.py`, exit 1). Its other non-none lines: `AWAITING A1: 138`, `I3 FAIL: 122`, `LOOP LIMIT: 122 (...)`, `UNTRACKED CHANGE: ab4effa ...` (pre-existing, as at df2bab4) and `INCOMPLETE: 133 (no log line for I2; ...)` (133 is being built by I2 now). `UNCOMMITTED STEP: none`, `STASH: none`, `SKIPPED: none`.

## Sent back / sent to Audit
Verdict PASS, round 1. Sent to Audit: work/138/07-audit-task.md.

Follow-ups (not blockers for 138):
1. The plan-level "If S0 has a failure, stop and report" collides with branch-state lines from other items. The i2-builder item-071 exception covers only `I3 FAIL:` / `A1 FAIL:` lines naming items sent back; `LOOP LIMIT:` and `UNTRACKED CHANGE:` lines that already show at the base commit are not covered. Suggest an EFFICIENCY item: S0 stop rules (R3/I1 templates) and the 071 exception name "lines present identically at the S0 commit, none naming this item" as expected.
2. Limit 1 stays: nothing checks that the env-fact rule is followed in task messages or hand-offs (A1 to count `orchestrator fact` lines without a command in its next audits).
3. check_pipeline's `_md_lines` treats a comment opener inside inline code in prose as an HTML comment start and hides every later marker (seen on this 06's first draft, INCOMPLETE as quoted under RI-017). Markdown renders inline code literally, so the person sees the markers that the check says are missing. Same family as RI-017; a candidate EFFICIENCY item or a note on 139.
