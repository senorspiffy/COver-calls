# 05 Build report - 119
Scratch dir: /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued

Base: 44a092f (daily-fixes/2026-11-28, on top of PR #41, a RULES BRANCH; I1 119 is HEAD). HEAD did not move during the build. Probe scripts, the mutant runner and every pycache dir are in the scratch dir above only. Mutants and C-OO ran only in the worktree `wt` (`git worktree add --detach` at 44a092f, inside the scratch dir) with the built tests/test_agent_tools.py copied in; `wt` was removed afterwards (`git worktree remove --force`). No `git stash`; the main checkout was not switched; no other item's file was touched. No brokerage connection (test and template only).

## Changes made (file: what changed)
- tests/test_agent_tools.py:
  - CASES: after `"kk2_plain_on_open_item": (`, 03 step 2's comment line and 5 entries, word for word: `kf1_block_item_one_col`, `kp1_plain_then_key_on_open_item`, `kp2_plain_at_block_header_col`, and (step 1 gave outcome (1) for both H rows, so h = 2) `kp3_block_dedent_inside`, `kp4_block_blank_wider`. No parser function changed.
  - Module docstring: (a) the "Item 115" paragraph's sentence from "Not checked (YAML's reading not checked):" to "`    t` / `  m`)." is deleted, so the paragraph ends "...This says nothing about what Claude Code does with such a file."; (b) 03's "Item 119" paragraph is added as the last paragraph, with `<versions>` = "PyYAML 6.0.1 (SafeLoader) and 6.0.3 (SafeLoader and CSafeLoader)" (from the step 1 header lines) and `<H1>` and `<H2>` both filled (outcome (1) for both). Wrapped at 77 columns by a script that treats each backtick span as one unbreakable token, so no id or backtick span is split (04 Extra research 3).
  - After `test_agent_tools_parser` (anchor `assert "Bash" in tools`): `KNOWN_RE` and `test_known_disagreements_named`, word for word from 03 step 3 (c).
- templates/build-plan.md: one line under `## Guardrail tests`, directly after the line starting `- Compound checks:` (found by text, matched once), 03 step 6's text verbatim. This is rule text: it needs the person's OK in PR review (the PR description must say so).

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
2
```
`git diff --stat`:
```
 templates/build-plan.md   |  1 +
 tests/test_agent_tools.py | 50 ++++++++++++++++++++++++++++++++++++++++++-----
 2 files changed, 46 insertions(+), 5 deletions(-)
```

## Connectivity check
- [x] every new function/rule is used: `test_known_disagreements_named` is collected and runs (206 passed; G1-G9 and C-OO each fail it). `KNOWN_RE` is read by it (G5 kills it). The 5 new CASES run through `test_agent_tools_parser` (`sorted(CASES)`) and are read by the guard. The template line is read by I1 in later build plans (item 120 anchors on it).
- [x] every input has a source, every output has a consumer: the CASES inputs are the 5 probe texts (step 1 asserts `"\n".join(lines) + "\n"` equals 03's text); `<versions>` comes from the probe header lines; the H fills come from the outcome table. The probe table and kill table are for I3 (re-run, must match) and A1.
- [x] every branch ends in a defined result: the guard fails with its own message on a missing docstring (C-OO), on 0 ids (G5), on a list mismatch either way (G1, G4), on a flipped kp (G2, G8, G9) and on a flipped kf (G3, G6, G7). The probe's outcome table had a defined row for each H result (here (1) for both). The mutant runner asserts each before-string matches exactly once and asserts the sha256 after restore; neither assert fired.
- [x] no leftover TODOs or unused files: `grep -nE "TODO|FIXME" tests/test_agent_tools.py` → no output. Probe, runner and paragraph files are in the scratch dir only.
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` → 38): all existing; the diff touches no ccbot/ file, so none is new or changed. In the diff, `assert tools is None and error is not None` is a guard that fails when either part is wrong (G6, G7), not a default. The two patterns the grep can't see (014): no dataclass field added; no `>`/`<` comparison added.
- Feasibility numbers (04 Guardrail tests), measured: kp/kf ids in CASES 0 before (F0 run has no such test; no key matched) → 5 after (`KNOWN_RE ids in docstring` line below lists 5, guard passes so CASES has the same 5); real-tree agent frontmatter unchanged (no parser change; `test_no_shell_agents_leave_commands_to_orchestrator` passed).

## Test output (pasted, not summarized)
Env check (RI-015), one per run; each run had its own fresh mkdtemp pycache dir:
```
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/iso
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-probe-t_wcast0
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-base-8g2du8m2
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-s3-a7yckc7i
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-OO-28yvjpjf 2
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-suite-zk79sgs3
```
(the `2` on the -OO line is `sys.flags.optimize`; the mutant rows print their own env line below.)

### Step 1, PyYAML probe (before any edit)
Runs: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso <scratch>/scripts/probe.py /home/claude/cover-calls isolated`; (ii) `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-probe-t_wcast0 python3 <scratch>/scripts/probe.py /home/claude/cover-calls usersite`. The probe imports `agent_tools` and `_fm` from the unedited tests/test_agent_tools.py and asserts each text equals 03's.

Output (i), as printed:
```
run isolated yaml 6.0.1 with_libyaml False file /usr/lib/python3/dist-packages/yaml/__init__.py dont_write_bytecode True pycache_prefix /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/iso
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/iso
D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106) | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
D5a | fm 'hooks:\n-\n b\n c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
D5b | fm 'a:\n  |\n    t\n  m\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
H1 | fm 'description: |\n    a\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
H2 | fm 'a: |\n    \n  x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
exit 0
```
Output (ii), as printed:
```
run usersite yaml 6.0.3 with_libyaml True file /root/.local/lib/python3.13/site-packages/yaml/__init__.py dont_write_bytecode True pycache_prefix /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-probe-t_wcast0
True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-probe-t_wcast0
D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106) | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'}
D5a | fm 'hooks:\n-\n b\n c: d\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ScannerError (mapping values are not allowed here) | CSafeLoader: ScannerError (mapping values are not allowed in this context)
D5b | fm 'a:\n  |\n    t\n  m\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
H1 | fm 'description: |\n    a\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
H2 | fm 'a: |\n    \n  x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
exit 0
```

Probe table:
| Text | Test result | Expected (03) | 6.0.1 SafeLoader | 6.0.1 CSafeLoader | 6.0.3 SafeLoader | 6.0.3 CSafeLoader | Result |
|---|---|---|---|---|---|---|---|
| D3 `hooks:` / `- \|` / ` x` | INDENT(4) | INDENT(4); loads `['x\n']` (F1) | loads {'hooks': ['x\n'], ...} | not measured (CSafeLoader absent, 6.0.1) | same | same | = F1 |
| D5 (a) `hooks:` / `-` / ` b` / ` c: d` | {Read, Write} | {Read, Write}; ScannerError (F2) | ScannerError (mapping values are not allowed here) | not measured (CSafeLoader absent, 6.0.1) | ScannerError (same) | ScannerError (mapping values are not allowed in this context) | = F2 |
| D5 (b) `a:` / `  \|` / `    t` / `  m` | {Read, Write} | {Read, Write}; ParserError (F3) | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | = F3 |
| H-1 `description: \|` / `    a` / `  b` | {Read, Write} | {Read, Write} (Self-check 4); loaders decide | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | outcome (1) → kp3 |
| H-2 `a: \|` / 4 spaces / `  x` | {Read, Write} | {Read, Write} (Self-check 5); loaders decide | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (same) | ParserError (did not find expected key) | outcome (1) → kp4 |

D-P: D3, D5 (a), D5 (b) equal F1-F3 in every measured loader of both builds. H-1 and H-2: every measured loader in both builds raises and the test gives {Read, Write}, so both are outcome (1) (not "anything else"): kp3 and kp4 pinned, h = 2. Probe inputs, loaders and versions were not edited.

### Base (before step 2)
```
$ python3 -m pytest -q tests/test_agent_tools.py   (last line)
200 passed in 0.22s
$ python3 -m pytest -q   (last line)
1170 passed, 1 skipped in 233.85s (0:03:53)
```
F0 = 200, S0 = 1170 passed, 1 skipped.

### After step 2 (CASES only)
```
205 passed in 0.17s
```
= F0 + 3 + h = 200 + 3 + 2, 0 failed.

### After step 3 (docstring + guard test)
```
206 passed in 0.16s
```
= F0 + 4 + h = 206. Docstring check (`ast.get_docstring`, both sides flattened with `" ".join(s.split())`), as printed:
```
Item 119 paragraph equals filled 03 text: True
YAML's reading not checked count: 2
kf1_block_item_one_col 1
kp1_plain_then_key_on_open_item 1
kp2_plain_at_block_header_col 1
kp3_block_dedent_inside 1
kp4_block_blank_wider 1
KNOWN_RE ids in docstring: ['kf1_block_item_one_col', 'kp1_plain_then_key_on_open_item', 'kp2_plain_at_block_header_col', 'kp3_block_dedent_inside', 'kp4_block_blank_wider']
```

### Step 4, mutants G1-G9 (kill table)
`python3 <scratch>/scripts/mutants.py <scratch> <scratch>/wt`; each row: exact before → after edits (each before-string asserted to match once), `python3 -m pytest -q -p no:cacheprovider tests/test_agent_tools.py --junitxml <pyc>/junit.xml` with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, failed ids and the first line of each failure message from the junit XML, restore with sha256 check. Output, as printed:
```
G1 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G1-fi7sch6c | 1 failed, 205 passed in 0.25s | failed: test_known_disagreements_named [AssertionError: docstring ids != CASES ids: ['kp1_plain_then_key_on_open_item']]
G2 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G2-p57ml1az | 1 failed, 205 passed in 0.21s | failed: test_known_disagreements_named [AssertionError: kp entry expects an error: kp5_block_item_one_col]
G3 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G3-kkess8wn | 1 failed, 205 passed in 0.20s | failed: test_known_disagreements_named [AssertionError: kf entry expects a pass: kf5_plain_at_block_header_col]
G4 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G4-8g2oh5zx | 1 failed, 205 passed in 0.21s | failed: test_known_disagreements_named [AssertionError: docstring ids != CASES ids: ['kf1_block_item_one_col']]
G5 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G5-zwbcfq_1 | 1 failed, 205 passed in 0.26s | failed: test_known_disagreements_named [AssertionError: no kp/kf ids in CASES (item 119 pins kf1, kp1, kp2 until fixed)]
G6 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G6-if2a0lln | 1 failed, 205 passed in 0.21s | failed: test_known_disagreements_named [AssertionError: kf entry expects a pass: kf1_block_item_one_col]
G7 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G7-lajytz7o | 2 failed, 204 passed in 0.31s | failed: test_agent_tools_parser[kf1_block_item_one_col] [AssertionError: assert 'indent matches no open level on frontmatter line 4 (item 106)' == None]; test_known_disagreements_named [AssertionError: kf entry expects a pass: kf1_block_item_one_col]
G8 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G8-ozq1rxm5 | 2 failed, 204 passed in 0.24s | failed: test_agent_tools_parser[kp1_plain_then_key_on_open_item] [AssertionError: assert {'Read', 'Write'} == {'Read'}]; test_known_disagreements_named [AssertionError: kp entry expects an error: kp1_plain_then_key_on_open_item]
G9 | env True /tmp/claude-0/-home-claude/0fe7a0ab-d35d-5488-98a7-15ef176eb0ab/scratchpad/i2-119-r1-hhswxued/pyc-G9-1plhsbhw | 2 failed, 204 passed in 0.28s | failed: test_agent_tools_parser[kp1_plain_then_key_on_open_item] [AssertionError: assert None == 'no key on frontmatter line 4 (item 096)']; test_known_disagreements_named [AssertionError: kp entry expects an error: kp1_plain_then_key_on_open_item]
restored sha256 5f7928db9f0aa59f7404111953e3decb9dde55b6152c56a49a811152fc09b065
ROWS 9
```
`sha256sum` after the runner: the worktree file and the main checkout's tests/test_agent_tools.py are both `5f7928db9f0aa59f7404111953e3decb9dde55b6152c56a49a811152fc09b065`.

Every row equals 04: G1-G6 1 failed (`F0 + 4 + h - 1` = 205 passed) with 03's/04's message; G7-G9 2 failed (204 passed), the guard plus the named parser case. 9 of 9 killed, 0 equivalent.

### C-OO (absent module `__doc__`)
In `wt`, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-OO-28yvjpjf python3 -OO -m pytest -p no:cacheprovider "tests/test_agent_tools.py::test_known_disagreements_named"` (prefix new, never used by an -O run). Output lines, as printed (filtered with `grep -E "AssertionError|^E |passed|failed"`):
```
E       AssertionError: module docstring missing (run without -OO)
E       assert None is not None
tests/test_agent_tools.py:812: AssertionError
========================= 1 failed, 1 warning in 0.15s =========================
```
The warning (second run, same command, fresh prefix `pyc-OO2-...`, `warnings summary` section): `PytestConfigWarning: assertions not in test modules or plugins will be ignored because assert statements are not executed by the underlying Python interpreter (are you using python -O?)`; that run ended `1 failed, 1 warning in 0.10s`. Equals 04: 1 failed with 03's message.

### Step 5, full suite
```
$ python3 -m pytest -q   (last line)
1176 passed, 1 skipped in 266.18s (0:04:26)
```
= S0 + 4 + h = 1170 + 6, 1 skipped.

Suite: 1176 passed, 1 skipped in 266.18s (0:04:26)

Named tests (`python3 -m pytest -q -p no:cacheprovider <3 ids> -rA`):
```
PASSED tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator
PASSED tests/test_pipeline_check.py::test_rules_branch_template_line[templates/build-plan.md]
PASSED tests/test_pipeline_check.py::test_rules_branch_template_line[templates/build-report.md]
PASSED tests/test_pipeline_check.py::test_added_rule_template_line
4 passed in 1.18s
```

### Step 6, template diff
```
$ git diff templates/build-plan.md
diff --git a/templates/build-plan.md b/templates/build-plan.md
index b7bbcfe..f103249 100644
--- a/templates/build-plan.md
+++ b/templates/build-plan.md
@@ -12,4 +12,5 @@ A check that another branch adds X (a caller, a key, a rule) counts only the lin
 - Feasibility: <rule> → <test pinning its count>
 - Missing inputs: <input> → <absent-case test>
 - Compound checks: <check, file:line> → one mutant per conjunct, each with the fixture it fails (assert or crash), or equivalent: <reason> (item 114)
+- Info rows: <probe info row> → the 03 text or fixture it supports; a measured result that contradicts text 03 fixed word for word (a docstring, a label, a count) is a Deviation that sends 03 back to R3, the same as a fixture mismatch (item 119)
 ## Expected result
```
One `+` line, no `-` line.

### Other checks
```
$ which python3.11 && python3.11 -m py_compile tests/test_agent_tools.py && echo "py311 compile ok"
/usr/bin/python3.11
py311 compile ok
$ python3 scripts/check_pipeline.py   (exit 0; lines naming 119 or a failure state)
119: in progress (FULL: next 05)
I3 FAIL: none
A1 FAIL: none
INCOMPLETE: none
SKIPPED: none
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: templates/build-plan.md, tests/test_agent_tools.py; no ccbot/, config/ or data/ file)

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

None. Every count and message equals 04 (F0 + 3 + h = 205, F0 + 4 + h = 206, ROWS 9 with the listed failed sets, C-OO 1 failed, S0 + 4 + h = 1176). No send-back: D-P had no mismatch and both H rows were outcome (1).

Notes, not plan changes:
1. The CASES comment line is 173 columns, because 03 step 2 gives it as one line word for word. The new CASES entries are at most 107 columns (`awk` lengths 90, 107, 104, 103, 91). No line-length check is configured in the repo (as 115/05 noted).
2. The mutant and C-OO runs pass `-p no:cacheprovider` (C-OO's command is 04's; the mutant command adds it and `--junitxml` to read the failed ids).
3. templates/build-plan.md gains rule text; it needs the person's OK in PR review, and the PR description must say so.
4. For A1 (03 D4, follow-up candidate, not changed here): the "(YAML's reading not checked)" labels at docstring L46-L49 (096) and L63-L67 (104) remain, unprobed.

## Recurring issues checked
Read logs/recurring-issues.md first. Checked against this output:
- RI-001 (ESCALATED): the guard's selector count is measured, not assumed: 0 kp/kf ids before, 5 after (docstring id list above, guard passes); `assert pinned` fails on 0 (G5). Real tree unchanged (no parser change).
- RI-014 (OPEN): no check_pipeline or git path in the change.
- RI-002 (GUARDED): no verdict assumed; H-1/H-2 pinned only after the measured outcome (1); a missing docstring fails closed (C-OO measured); 0 ids fails closed (G5).
- RI-006 (GUARDED): `ROWS 9` is the runner's printed line; file counts from the commands above.
- RI-015 (GUARDED): every probe, mutant, -OO and suite run had PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (run (i): `-I -B -X pycache_prefix=`); env lines pasted; the -OO prefix was never used by an -O run.
- RI-012 (GUARDED): ids read with an anchored regex and `fullmatch`; both mismatch directions killed (G1, G4).
- RI-008 (GUARDED): `python3.11 -m py_compile` ok.
- RI-009 (GUARDED): own mkdtemp dir, worktree inside it and removed, no `git stash`, main checkout not switched.
- RI-010 (GUARDED): log line via `--log`, tests field = the `Suite:` line.
- RI-004/RI-005: 03's expected counts and messages confirmed by running them; no hand total.
- RI-003, RI-007, RI-011, RI-013 do not apply (no calendar, scope, merge base or realtest path).

RI-001: ESCALATED, unchanged (selector count measured: 0 before, 5 after; guard fails on 0)
RI-002: GUARDED, unchanged. Near miss (119) closed as documentation: D3 kf1, D5 (a)/(b) kp1/kp2, H-1/H-2 kp3/kp4 pinned and named, guard mutants G1-G9 killed, C-OO fails closed
RI-006: GUARDED, held (`ROWS 9` from the runner)
RI-014: OPEN, unchanged (not touched)
RI-015: GUARDED, held (env lines pasted; fresh prefix per run, -OO prefix unused by -O)
