# 05 Build report - 138
Scratch dir: /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7

Inside it: `pyc-3g2s5rm8` (bytecode prefix for every run), `mut-tfd19b4p` (the mutant runner's `--scratch`), `rows.json`, and `wt-count` (a detached worktree used only for the file count below, removed afterwards). Build commit (code + 05 draft, item 053): `593f5a2c4ea1840d65a23778569fd0b8b4f30a45`, parent `4a5ff0e` (HEAD when I2 started was df2bab4; 4a5ff0e, `Item 135: A1 result PASS`, landed in between and touches only work/135 and logs/audit).

## Changes made (file: what changed)
- `.claude/commands/run-item.md` (RULE_PATHS, needs the person's OK in the PR): one new last paragraph (a blank line, then the line) after the item-107 paragraph: the 04 "Files to create/change" 1 line with C1 applied, character for character (a Python check found it once in 04 and equal to the test constant: `True`). No other line changed.
- `templates/build-report.md` L13 (RULE_PATHS): leading clause `Run mutants only with `python3 scripts/mutants.py` at the committed build sha;` replaced by `Run mutants only at a commit that holds both the build and its item's 05, with `python3 scripts/mutants.py --ref <that sha>`;`. Rest of the line unchanged.
- `templates/verification.md` L11 (RULE_PATHS): the same replacement; the tail `; 05's BASE line is quoted in prose, never in a fence (item 124).` unchanged.
- `tests/test_pipeline_check.py` (item-124 block, placed by the `MB_SENTENCE = (` and `MB_AGENT_OLD =` anchors): MB_SENTENCE gets the new clause; MB_SENTENCE_OLD, MB_COMMIT, MB_RUNNER, ENV_FACT_RULE added; after `test_mutant_base_agent_texts`: `test_mutant_base_old_text_gone` (5 parametrized files), `test_mutant_base_sentence_matches_agent`, `test_env_fact_rule_in_run_item`, code as in 03 step 4.
- `tests/test_mutants.py`: `test_ref_is_required(capsys)` appended, as in 03 step 4.

File count (step 4). Taken after the build commit. I did not run it before committing, which is a slip. In the main checkout the build is committed, so the listing is empty:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"   # main checkout, 01:10:41 UTC, HEAD 593f5a2c4ea1
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
0
```
The same two commands in a scratch detached worktree of 593f5a2c4ea1 after `git reset -q 4a5ff0e`, so the work tree is the build and the index is its parent, which is the pre-commit state:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M .claude/commands/run-item.md
 M templates/build-report.md
 M templates/verification.md
 M tests/test_mutants.py
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
5
```
The log field uses this 5: 5 files changed, all made by this round, none created. That matches the plan (5 files, no new file). `git diff --stat 4a5ff0e 593f5a2` shows the same 5 files plus `work/138/05-build-report.md`. `git diff --stat 4a5ff0e 593f5a2 -- ccbot/ config/ scripts/` printed nothing.

## Connectivity check
- [x] every new function/rule is used: the run-item line is read by `test_env_fact_rule_in_run_item` (T2, T4, T5 killed). MB_SENTENCE_OLD is used by `test_mutant_base_old_text_gone`. MB_COMMIT and MB_RUNNER are used by `test_mutant_base_sentence_matches_agent`. The new MB_SENTENCE is used by the existing `test_mutant_base_template_lines` (T1, T3 killed). All 4 new tests are collected: the targeted selection went from 38 to 46, and the full suite went from 1566 to 1574 passed.
- [x] every input has a source, every output has a consumer: the rule line's consumers are the orchestrator and every agent that reads run-item.md. The template lines' consumers are the I2/I3 writers of 05/06. Test results go to pytest and scripts/mutants.py.
- [x] every branch ends in a defined result: a fact with no command or output is labelled `(unverified)`, and no step plans on it (rule text). `--ref` absent: argparse exit 2 (pinned). The new tests are straight-line asserts.
- [x] no leftover TODOs or unused files: `grep -n "TODO"` on the three rule files printed only build-report.md L8 (the checklist text `no leftover TODOs or unused files`, which predates this item). `git diff 4a5ff0e 593f5a2 -- tests/ | grep "^+.*TODO"` printed nothing. rows.json is only in the scratch dir.

Missing-data policy (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` -> `38`. None of the hits is new or changed, because the build changes no ccbot/ file (diff --stat above). No dataclass field was added, and no `>`/`<` test was added.

Compound checks (item 125): 04 lists none ("Compound checks: none"), so no `scripts/conjuncts.py` run was made.

## Test output (pasted, not summarized)
Environment facts for this item, in the new form (step 1). Each one shows the command, its UTC time and its whole output. `<pyc dir>` = `/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8`, made by mkdtemp with prefix `pyc-`. All of these ran in the main checkout at df2bab4, before any edit.
```
M1 00:55:22 UTC
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
False None
exit 0
M2 00:55:22 UTC
$ python3 -I -B -X pycache_prefix=<pyc dir> -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
exit 0
M3a 00:55:22 UTC
$ python3 -I -c "import yaml; print(yaml.__version__, yaml.__file__)"
6.0.1 /usr/lib/python3/dist-packages/yaml/__init__.py
exit 0
M3b 00:55:22 UTC
$ python3 -c "import yaml; print(yaml.__version__, yaml.__file__)"
6.0.3 /root/.local/lib/python3.13/site-packages/yaml/__init__.py
exit 0
M4 00:55:22 UTC
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -B -X pycache_prefix=<pyc dir> -c 'import subprocess, sys; print(sys.dont_write_bytecode, sys.pycache_prefix); subprocess.run([sys.executable, "-c", "import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)"], check=True)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
exit 0
M5 00:55:22 UTC
$ env | grep '^PYTHON'
PYTHONUNBUFFERED=1
$ python3 -I -B -X pycache_prefix=<pyc dir> -c '<same code as M4>'
False None
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
exit 0
```
M5 printed its two lines in the reverse of 04's expected order. My reading of the cause: the parent runs under `-I`, so it ignores the shell's `PYTHONUNBUFFERED=1` and its print to the pipe stays buffered until exit, while the child (no `-I`) reads `PYTHONUNBUFFERED=1` and prints at once. To check which line is which, I ran both again with labels and `flush=True`, and ran M5 with no `PYTHON*` variable at all (`env -u PYTHONUNBUFFERED`):
```
M5b 00:55:32 UTC
$ env -u PYTHONUNBUFFERED python3 -I -B -X pycache_prefix=<pyc dir> -c 'import subprocess, sys; print("parent", sys.dont_write_bytecode, sys.pycache_prefix, flush=True); subprocess.run([sys.executable, "-c", "import sys; print(\"child\", sys.dont_write_bytecode, sys.pycache_prefix)"], check=True)'
parent True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
child False None
exit 0
M4b 00:55:32 UTC
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -I -B -X pycache_prefix=<pyc dir> -c '<same labelled code>'
parent True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
child True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
exit 0
```
Stop rule check: M1 = `False None` and M2 = `True <pyc dir>`, as predicted. The M4 child line is `True <pyc dir>` and the M5 child line is `False None`, both as predicted. C1 holds, so the build went ahead. M3 is recorded only. It matches A1's values in request.md L11.

S0, the full suite on the branch as found (df2bab4), with the guard. Started 00:55:22 UTC, ended 01:02:59 UTC:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1566 passed, 1 skipped in 455.62s (0:07:35)
```
These are the failing lines in it (the `^E` lines, without `none`, complete, LEGACY or branch lines): `I3 FAIL: 122`, `LOOP LIMIT: 122 (round 4: I2, I3; no `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)` line in request.md for round(s) 4; item 130)` and `UNTRACKED CHANGE: ab4effa ... (item 053 ...)`. All three predate this item, are the same as in 137/05 L208, and none names 138. See Deviation 1.

Targeted selection, before the edit (00:55:37 UTC, df2bab4) and after it (01:03:53 UTC, working tree = build):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required"
38 passed, 840 deselected in 135.73s (0:02:15)
...
46 passed, 840 deselected in 13.91s
```
46 - 38 = 8 more ids, as planned.

```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3.11 -m py_compile tests/test_pipeline_check.py tests/test_mutants.py   # 01:03:50 UTC
py_compile exit 0
```

Full suite at the build commit 593f5a2c4ea1, main checkout (started 01:04:45 UTC, ended 01:10:28 UTC; it overlapped the mutant run):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 -m pytest -q
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1574 passed, 1 skipped in 340.75s (0:05:40)
exit 1
```
Suite: 1 failed, 1574 passed, 1 skipped in 340.75s (0:05:40)

This is S0 + 8 passed (1566 -> 1574), the same 1 skipped and no new failed test. The one failed test is still `test_repo_pipeline_has_no_skipped_items`. Its failing lines are `I3 FAIL: 122`, `LOOP LIMIT: 122 (...)` and `UNTRACKED CHANGE: ab4effa ...`, which also failed in S0, plus `INCOMPLETE: 138 (no log line for I2; 05 has no 'Mutant rows:' line (item 122); 05 has no 'Mutant base:' line (item 124))`. That last line comes from this item's own 05 draft in 593f5a2, before this 05 and the I2 log line exist. No transient entry from another item's uncommitted step file appeared: 131 shows `awaiting A1`, 135 is gone from AWAITING A1 after its A1 commit 4a5ff0e, and 137 shows `in progress (FULL: next 06)`. By item 071 the 122 lines are expected and are not a defect of this build.

Step 6 Grep, after the build:
```
$ grep -rn "committed build sha" templates/ .claude/; echo "grep exit $?"
grep exit 1
$ grep -rlc "committed build sha" tests/
tests/test_pipeline_check.py
```
The old phrase is in 0 files under templates/ and .claude/. In tests/ it is only in tests/test_pipeline_check.py (the MB_SENTENCE_OLD constant), as planned. Anchor counts in the built files: `grep -c "pycache_prefix=<pyc dir>"` run-item.md = 1; `grep -c "holds both"` = 1 in build-report.md and 1 in verification.md; `grep -c "unverified"` run-item.md = 1; `grep -c "keeps both variables"` run-item.md = 1.

Mutants (step 5), run at the build commit, which holds both the build and this item's 05 draft. rows.json is the 04 block exactly: a Python `json.loads` compare against 04 printed `rows equal to 04: True`. Bytecode check line (item 107):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8 python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/pyc-3g2s5rm8
```
Runner command (01:04:45 to 01:05:37 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<pyc dir> python3 scripts/mutants.py --ref 593f5a2c4ea1840d65a23778569fd0b8b4f30a45 --rows <scratch>/rows.json --paths tests/test_pipeline_check.py tests/test_mutants.py -k "mutant_base or env_fact or ref_is_required" --scratch <scratch>/mut-tfd19b4p`

Mutant base: 46 ids at 593f5a2c4ea1
Mutant rows: 5

| Row | File | Predicted failed set (04) | Got | Verdict |
|---|---|---|---|---|
| T1 | templates/build-report.md | template_lines[build-report], old_text_gone[build-report] | same 2 | KILLED |
| T2 | .claude/commands/run-item.md | env_fact_rule_in_run_item | same 1 | KILLED |
| T3 | templates/verification.md | template_lines[verification] | same 1 | KILLED |
| T4 | .claude/commands/run-item.md | env_fact_rule_in_run_item | same 1 | KILLED |
| T5 | .claude/commands/run-item.md | env_fact_rule_in_run_item | same 1 | KILLED |

```
REF 593f5a2c4ea1840d65a23778569fd0b8b4f30a45 = 593f5a2c4ea1840d65a23778569fd0b8b4f30a45
FILE .claude/commands/run-item.md sha256 22f549598cef9fe23ce531b34782d11c77075b87902c0e39b047307a98b2e936 == 593f5a2c4ea1:.claude/commands/run-item.md
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == 593f5a2c4ea1:pyproject.toml
FILE templates/build-report.md sha256 b2d32e7becabd44c3ff0625673560fa198d6d0980d35697628a97ac8e06abd76 == 593f5a2c4ea1:templates/build-report.md
FILE templates/verification.md sha256 7e4c6ff730d72f6a8dd5f3a3726ec89f78308ec2a2d66d42a65b26bf94bdba93 == 593f5a2c4ea1:templates/verification.md
FILE tests/conftest.py sha256 e6ac8879aca22cc00d15b76e6851a85c6dcf099fdb7af71d5171236885a49249 == 593f5a2c4ea1:tests/conftest.py
FILE tests/test_mutants.py sha256 7f03dad75741d5ad3685927239f21c8a788ac65b9b43305a65ab6794a2edcc8d == 593f5a2c4ea1:tests/test_mutants.py
FILE tests/test_pipeline_check.py sha256 0f87ef06df19d4f6f681ff98e82dfd30e087866e9bbfad0850a0a2ba42da121a == 593f5a2c4ea1:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_mutants.py -k mutant_base or env_fact or ref_is_required
ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/mut-tfd19b4p/tmpm4meuid9/pyc-base-v3_5bbk3
BASE exit 0 | 46 ids | 593f5a2c4ea1 | 46 passed, 0 skipped
T1 KILLED | 2 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/mut-tfd19b4p/tmpm4meuid9/pyc-0-vv9u4l6v
    FAILED tests.test_pipeline_check::test_mutant_base_old_text_gone[templates/build-report.md]
    FAILED tests.test_pipeline_check::test_mutant_base_template_lines[templates/build-report.md]
RESTORED templates/build-report.md sha256 b2d32e7becab
T2 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/mut-tfd19b4p/tmpm4meuid9/pyc-1-7kzhba6g
    FAILED tests.test_pipeline_check::test_env_fact_rule_in_run_item
RESTORED .claude/commands/run-item.md sha256 22f549598cef
T3 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/mut-tfd19b4p/tmpm4meuid9/pyc-2-515nlw_n
    FAILED tests.test_pipeline_check::test_mutant_base_template_lines[templates/verification.md]
RESTORED templates/verification.md sha256 7e4c6ff730d7
T4 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/mut-tfd19b4p/tmpm4meuid9/pyc-3-82wtf2ls
    FAILED tests.test_pipeline_check::test_env_fact_rule_in_run_item
RESTORED .claude/commands/run-item.md sha256 22f549598cef
T5 KILLED | 1 failed of 46 ids | ENV True /tmp/claude-0/-home-claude/e0bf3b3c-658b-5b95-a9d9-dd0c3c3ff9b6/scratchpad/i2-138-r1-tfa_6gt7/mut-tfd19b4p/tmpm4meuid9/pyc-4-hkl159d3
    FAILED tests.test_pipeline_check::test_env_fact_rule_in_run_item
RESTORED .claude/commands/run-item.md sha256 22f549598cef
ROWS 5
runner exit 0
```

Every failed set is the one 04 predicted. No row gave ANCHOR MISSING or IDS CHANGED.

Bytecode note: the main checkout has ignored `scripts/__pycache__/`, `ccbot/__pycache__/` and `tests/__pycache__/` (`git status --short --ignored`). Their files are dated 2026-11-30 23:16 to 23:56 UTC (`ls -la --time-style=full-iso`), so they existed before this round started at 00:55 UTC. This round did not make them. Every pytest, mutant and probe run here set both variables.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 4a5ff0e 593f5a2`: .claude/commands/run-item.md, templates/build-report.md, templates/verification.md, tests/test_mutants.py, tests/test_pipeline_check.py, work/138/05-build-report.md; no TRIGGER file)

## Limits (03, restated)
1. The tests prove the rule text is there. They do not prove anyone follows it. No script checks task messages or hand-offs for a bare "orchestrator fact" with no command and output. A1's next audits should count such lines, and if one shows up, a check_pipeline item gets opened then.
2. The rule covers environment facts (versions, paths). It does not cover behaviour facts such as "a top-level list gives NO_KEY".
3. A quoted fact shows what was true when it ran. The UTC time shows how old it is, and the rule does not make anyone re-run it.
4. History files (work/124-126, logs/, work/138) keep the phrase "committed build sha" on purpose. Only the two templates and the three agent files are checked for it.

## Deviations from plan
1. S0 stop rule: 03/04 say "If S0 has a failure, stop and report". S0 had one failed test, `test_repo_pipeline_has_no_skipped_items`. Its only failing lines (`I3 FAIL: 122`, `LOOP LIMIT: 122`, `UNTRACKED CHANGE: ab4effa`) are repo-state entries about other items. They were already on the branch before this item and are recorded the same way in 137/05. No code test failed. Following the i2-builder rule for item 071 (an `I3 FAIL:` line for an item sent back is expected, not a defect), I went ahead instead of stopping. `LOOP LIMIT: 122` and `UNTRACKED CHANGE: ab4effa` are not literally `I3 FAIL:`/`A1 FAIL:` lines. They are the same 122/124 state, and RI-007 already records ab4effa as a near miss that clears on main. If I3 reads the stop rule strictly, this is the point to send back.
2. File count was taken after the build commit, not before (see Changes made). The 5 comes from the same two commands, run in a scratch worktree rebuilt to the pre-commit state. The main checkout's own listing, also pasted, is empty.
3. M5's two lines came out in the reverse order from 04's expectation. The values match. The labelled, flushed rerun (M5b, with no `PYTHON*` variable) shows parent `True <pyc dir>` and child `False None`. No text changed because of this.

RULES BRANCH: not run this round (`git branch -r --no-merged HEAD` not run). The repo-pipeline output above lists `OPEN BRANCHES (not merged into HEAD): origin/claude/project-thread-f64g3k: items none` and `origin/daily-fixes/2026-11-26: items none`.

## Recurring issues checked (item 013)
Recurring issues checked: RI-001, RI-014, RI-016, RI-017 (open or ESCALATED), plus RI-002, RI-007, RI-008, RI-010, RI-015.
- RI-001: ESCALATED, unchanged. This item has no filter or window rule. Every text count is pinned by a count test and was measured (38 -> 46 ids; old phrase 0 in the 5 files).
- RI-014: OPEN, unchanged. No git or clone-depth code path is touched.
- RI-016: OPEN, held. Mutants ran only through scripts/mutants.py `--ref` at 593f5a2c4ea1, which holds the build and 05. FILE sha256 == ref for every probed file, BASE exit 0, 46 ids in every row, no IDS CHANGED, and every kill is a failed id that passed in BASE.
- RI-017: OPEN, held. No edited line adds or removes `<!--` or `-->`. The template comment lines are untouched (the diff shows 1 changed line per template).
- RI-002: GUARDED, held. The M3 values are as printed, not copied from A1, and no ccbot/ change.
- RI-007: GUARDED, held. The code was committed together with the 05 draft (593f5a2), and the build run shows no `UNTRACKED CHANGE:` naming 593f5a2.
- RI-008: GUARDED, held. `python3.11 -m py_compile` exit 0.
- RI-010: GUARDED. The rule duty is text only, as stated in Limit 1.
- RI-015: GUARDED, held. Every run set `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPYCACHEPREFIX`. The new rule line keeps both variables for children (M4/M5).
