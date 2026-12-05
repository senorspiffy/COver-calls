# 06 Verification - 114
Verdict: PASS (round 1)
Sent back to: none
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-114-r1-zk7aqao3

I3 made the dir above with `tempfile.mkdtemp(prefix="i3-114-r1-", ...)`. Inside it, two worktrees of the head commit 9849015 were made with `git worktree add --detach`: `wt` (full suite, probe input, compile, check scripts) and `wtm` (mutants only, so a mutant never overlaps the full run). Nothing ran in the main checkout except `check_handoff.py` (read-only), `check_pipeline.py` and the writes of this file, 07 and the log line. No `git stash`. `wtm` ends clean (`git status --short` → 0 lines), and the file sha256 after the last row equals the head file.

## I1 audit (plan vs research)
- Files 1 lists the 8 CASES word for word as in 03 step 1 (ids, `_fm` args, expectations). Files 2 is the 03 step 4 template line word for word. Both match.
- The T0-T6 order covers 03 steps 1-5: T2 = step 2 with rule D-P, T3 = step 3 with all 24 rows, criteria (a)-(e), and the M82-M88/M73-M75 re-runs, T4 = step 4, T5 = step 5. The Rule trace has a row for every map step, D1-D5, D-P, the removed claim (row 73) and Missing inputs. D3 (do not fix the false INDENT(4)) is DROPPED, and 03 gives the reason.
- Unsourced additions: none that change scope. Extra research 1 (MC/DC) has two URLs and changes nothing in the plan. Extra research 2 (compare full node ids) and 3 (fresh copy per mutant, restore checked by hash) only make 03 step 3 checkable, and 03 already asks for both (RI-012, "restores the file").
- The "Guardrail tests" section of 04 applies the new Compound checks line to this item. S7, S11 and S15 are listed as equivalent, with 03's reasons.

## I2 audit (build vs plan)
- `git diff 9849015~1 9849015 -- tests templates` shows exactly what 04 Files 1 and 2 ask for: 8 entries after `k4_reopened_level_map`, before the closing `}`, and one `+` line under `## Guardrail tests` after `- Missing inputs:`. Nothing is removed. `_frontmatter_error`, `_node`, the constants and the docstring are untouched. `grep -cE "\.get\(|setdefault|or 0|else 0|TODO"` on the `-U0` diff → 0.
- Commit 9849015 touches only templates/build-plan.md, tests/test_agent_tools.py, work/114/05 and its own log line. No ccbot/, config/ or data/ file.
- Connectivity, redone: there is no new function. The 8 CASES run through `test_agent_tools_parser` (`sorted(CASES)`). The AST of `CASES` has 166 keys (158 + 8), and the agent_tools file gives 181 passed. The template line is read by I1, and 04 already uses it. Every fixture ends in a named error or `{Read, Write}`.
- Grep reasons in 05: the missing-data grep over ccbot/ gives 38 hits for me too. All are existing code, because the diff has no ccbot/ file. That reason holds. Data-hole edge checks do not apply: there is no data window.
- 05's deviations: (1) the T5 failure is the item 071 case, confirmed below. (2) The hook plugin is the RI-012-safe way to collect ids. (3) M82-M88 and M73-M75 were rebuilt from 111's forms. I rebuilt them myself, and each still fails its whole 111/06 list. These are accepted. None of them changes the plan.
- Rule the person follows (001): not changed. This is a test-only item. The only rule text is the template line, and it needs the person's OK in PR review (04 Files 2).
- Text classification (item 059, RI-012): this item adds no code that classifies text. The kill comparison (mine and I2's) reads `item.nodeid` and `excinfo.type.__name__` from a pytest hook, never from output text.
- Simulator rule (item 062): does not apply (no simulator or replay).

## Tests re-run (output)
Full suite at 9849015, in `wt` (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-full python3 -m pytest -q -p no:cacheprovider`):
```
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1138 passed, 1 skipped in 174.97s (0:02:54)
```
Suite: 1 failed, 1138 passed, 1 skipped in 174.97s (0:02:54)

This equals 05's T5 counts. The one failure has a single cause. From its assertion text: `117: I3 FAIL (FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and `I3 FAIL: 117`. Every other summary line reads `none`: A1 FAIL, INCOMPLETE, UNTRACKED CHANGE, UNCOMMITTED STEP, STASH, SKIPPED. 114 reads `in progress (FULL: next 06)`. This is the item 071 case and not a defect of 114. 1138 + 1 = 1139 = B (1131) + 8.

Targeted runs in `wt`:
```
$ pytest -q -p no:cacheprovider tests/ -k "test_no_shell_agents_leave_commands_to_orchestrator or rules_branch_template_line"
3 passed, 1137 deselected in 2.28s
$ pytest -q -p no:cacheprovider -rs tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed in 0.17s
$ python3.11 -m py_compile tests/test_agent_tools.py && echo py311 ok
py311 ok
```
Oldest-Python test (items 027, 032): it passed and did not skip. python3.11 is on PATH (/usr/bin/python3.11). python3.10 is not, so the 3.11 compile is the one that ran.

check_handoff (run in `wt` and in the main checkout, same output, exit 0):
```
sources count (unique URLs in 01-research.md): 2
fact-check rows: 82
totals line: 82 rows -> 74 as-is, 7 fixed, 1 removed
PASS
```

PyYAML probe, re-run with my own script (`<scratch>/tools/probe.py`). It rebuilds each sc fixture's frontmatter from the `_fm(...)` args in the AST of the head file (`_fm` = `"---\n" + "\n".join(lines) + "\n---\nbody\n"`, L447-L448), plus the D3 info shape.
(i) `python3 -I -B -X pycache_prefix=<scratch>/iso tools/probe.py <wt>/tests/test_agent_tools.py`
(ii) `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-probe python3 tools/probe.py ...`
```
yaml 6.0.1 with_libyaml False /usr/lib/python3/dist-packages/yaml/__init__.py True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-114-r1-zk7aqao3/iso
info_D3 | 'hooks:\n- |\n x\ntools: Read, Write\n' | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc1_block_item_dedent | 'hooks:\n- |\n  x\n b\ntools: Read, Write\n' | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc2_block_item_content_col | 'hooks:\n- |\n  x\n  b\ntools: Read, Write\n' | SafeLoader: loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc3_nested_item_then_plain | 'hooks:\n- - a\n  b\ntools: Read, Write\n' | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc4_nested_item_then_item | 'hooks:\n- - a\n  - b\ntools: Read, Write\n' | SafeLoader: loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc5_stale_kind_relanded | 'hooks:\n  a: v\nname:\n- - x\n  b\ntools: Read, Write\n' | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc6_plain_under_key_then_dash | 'a:\n  b\n  - x\ntools: Read, Write\n' | SafeLoader: loads {'a': 'b - x', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc7_empty_item_then_key | 'hooks:\n-\n  b: c\ntools: Read, Write\n' | SafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc8_item_then_one_col | 'hooks:\n- a\n b\ntools: Read, Write\n' | SafeLoader: loads {'hooks': ['a b'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
yaml 6.0.3 with_libyaml True /root/.local/lib/python3.13/site-packages/yaml/__init__.py True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-114-r1-zk7aqao3/pyc-probe
info_D3 | 'hooks:\n- |\n x\ntools: Read, Write\n' | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'}
sc1_block_item_dedent | 'hooks:\n- |\n  x\n b\ntools: Read, Write\n' | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
sc2_block_item_content_col | 'hooks:\n- |\n  x\n  b\ntools: Read, Write\n' | SafeLoader: loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'}
sc3_nested_item_then_plain | 'hooks:\n- - a\n  b\ntools: Read, Write\n' | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: ScannerError (could not find expected ':')
sc4_nested_item_then_item | 'hooks:\n- - a\n  - b\ntools: Read, Write\n' | SafeLoader: loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'}
sc5_stale_kind_relanded | 'hooks:\n  a: v\nname:\n- - x\n  b\ntools: Read, Write\n' | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: ScannerError (could not find expected ':')
sc6_plain_under_key_then_dash | 'a:\n  b\n  - x\ntools: Read, Write\n' | SafeLoader: loads {'a': 'b - x', 'tools': 'Read, Write'} | CSafeLoader: loads {'a': 'b - x', 'tools': 'Read, Write'}
sc7_empty_item_then_key | 'hooks:\n-\n  b: c\ntools: Read, Write\n' | SafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'}
sc8_item_then_one_col | 'hooks:\n- a\n b\ntools: Read, Write\n' | SafeLoader: loads {'hooks': ['a b'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['a b'], 'tools': 'Read, Write'}
```
Every verdict and every loaded value equals 05's T2 table, in both interpreters and both loaders. sc1, sc3 and sc5 raise. sc2, sc4, sc6, sc7 and sc8 load. 6.0.1 and 6.0.3 agree on every shape. No D-P stop.

Kill table, re-run with my own runner (`<scratch>/tools/run.py` plus hook plugin `<scratch>/tools/i3plug.py`) in `wtm` only. For each row the runner:
- asserts that the before string occurs exactly once (exit 2 otherwise; for M88 it did exit 2 at first, on my own wrong indentation, and I fixed my string, not the file);
- writes the after string;
- runs `python3 -m pytest -q -p no:cacheprovider -p i3plug tests/test_agent_tools.py` with PYTHONDONTWRITEBYTECODE=1 and a fresh mkdtemp PYTHONPYCACHEPREFIX, and asserts the child prints `True <that dir>` (RI-015);
- restores the original bytes and asserts the sha256.

Survivors (I3b, I3c, B5, I3e, B1, B2, B3, S9) must fail exactly the listed ids. The other rows must fail a superset of them. S7, S11 and S15 must fail none. Ids come from `item.nodeid` and the exception class from `call.excinfo.type.__name__`. No test outside `test_agent_tools_parser` failed in any row.

Env check (BUILD row): `ENV True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i3-114-r1-zk7aqao3/pyc-BUILD-...` (each row asserts its own dir).
```
BUILD: 181 passed in 0.10s | failed {}
I3b: 1 failed, 180 passed in 0.12s | n 1 | exc ['AssertionError'] | missing - | extra 0 | OK
    AssertionError: sc1_block_item_dedent
I3c: 2 failed, 179 passed in 0.13s | n 2 | exc ['AssertionError'] | missing - | extra 0 | OK
    AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded
B5: 2 failed, 179 passed in 0.13s | n 2 | exc ['AssertionError'] | missing - | extra 0 | OK
    AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded
I3e: 1 failed, 180 passed in 0.12s | n 1 | exc ['AssertionError'] | missing - | extra 0 | OK
    AssertionError: sc6_plain_under_key_then_dash
B1: 1 failed, 180 passed in 0.11s | n 1 | exc ['AssertionError'] | missing - | extra 0 | OK
    AssertionError: sc7_empty_item_then_key
B2: 1 failed, 180 passed in 0.12s | n 1 | exc ['AssertionError'] | missing - | extra 0 | OK
    AssertionError: sc8_item_then_one_col
B3: 7 failed, 174 passed | n 7 | exc ['AssertionError'] | missing - | extra 0 | OK
S1: 138 failed, 43 passed | n 138 | exc ['IndexError'] | missing - | extra 137 | OK
S2: 138 failed, 43 passed | n 138 | exc ['KeyError'] | missing - | extra 137 | OK
S3: 57 failed, 124 passed | n 57 | exc ['AssertionError'] | missing - | extra 54 | OK
S4: 18 failed, 163 passed | n 18 | exc ['KeyError'] | missing - | extra 17 | OK
S5: 7 failed, 174 passed | n 7 | exc ['AssertionError'] | missing - | extra 6 | OK
S6: 1 failed, 180 passed | n 1 | exc ['AssertionError'] | missing - | extra 0 | OK
S7: 181 passed | n 0 | exc [] | OK
S8: 66 failed, 115 passed | n 66 | exc ['KeyError'] | missing - | extra 63 | OK
S9: 5 failed, 176 passed | n 5 | exc ['AssertionError', 'KeyError'] | missing - | extra 0 | OK
    AssertionError: sc5_stale_kind_relanded
    KeyError: sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item
S10: 3 failed, 178 passed | n 3 | exc ['AssertionError'] | missing - | extra 0 | OK
S11: 181 passed | n 0 | exc [] | OK
S12: 1 failed, 180 passed | n 1 | exc ['AssertionError'] | missing - | extra 0 | OK
S13: 18 failed, 163 passed | n 18 | exc ['AssertionError'] | missing - | extra 16 | OK
S14: 5 failed, 176 passed | n 5 | exc ['IndexError'] | missing - | extra 4 | OK
S15: 181 passed | n 0 | exc [] | OK
S16: 4 failed, 177 passed | n 4 | exc ['AssertionError'] | missing - | extra 1 | OK
M82: 4 failed, 177 passed | n 4 | missing - | extra 1 | OK
M83: 3 failed, 178 passed | n 3 | missing - | extra 2 | OK
M84: 2 failed, 179 passed | n 2 | missing - | extra 0 | OK
M85: 2 failed, 179 passed | n 2 | missing - | extra 0 | OK
M86: 2 failed, 179 passed | n 2 | missing - | extra 0 | OK
M87: 2 failed, 179 passed | n 2 | missing - | extra 1 | OK
M88: 11 failed, 170 passed | n 11 | missing - | extra 4 | OK
M73: 5 failed, 176 passed | n 5 | missing - | extra 1 | OK
M74: 4 failed, 177 passed | n 4 | missing - | extra 3 | OK
M75: 4 failed, 177 passed | n 4 | missing - | extra 1 | OK
RESTORED sha256 876cc61bdb8ec8b97fca1da004586868a5e7e41be64ad308e5b4ec0664fb75ff == 876cc61bdb8ec8b97fca1da004586868a5e7e41be64ad308e5b4ec0664fb75ff | mismatches 0
```
(Timings are trimmed for rows after B3. The full output is in `<scratch>/mut.txt`.) Every pytest count, failed set and exception class equals 05's kill table, row by row: 21 of 24 rows killed, and S7, S11 and S15 are equivalent. Every M82-M88 and M73-M75 row fails its whole 111/06 list, with the same extra ids 05 recorded. The head file's sha256 also equals the post-T1 hash in 05.

BUG guardrail (step 3):
- Fix and prevention are both in place: the 8 fixtures (fix) and the Compound checks template line (prevention) are both in 9849015.
- The guardrail would have caught the original error. At 111's build, I3b, I3c, B5, I3e, B1 and B2 all survived (logs/audit/2026-11-27-111.md F-1/F-2). On the head file, each of these exact source mutants now fails its named fixture (rows above: I3b → sc1, I3c/B5 → sc3+sc5, I3e → sc6, B1 → sc7, B2 → sc8). A plan built from the new template line has to list such a row for each conjunct, which is the step that was missing in 111.
- RI-001 feasibility: the counts this item cites were all re-measured, and they match the text in 03/04. They are 166 CASES keys (AST), 181 tests in the file, 3 error + 5 pass, 6 of 6 survivors killed and 21 of 21 real lines (`test_no_shell_agents...` passes).
- RI-002 restore-a-default probe: this item removes no default and adds none, so there is nothing to put back. The closest check is S2/S4/S8/S9 (an assignment skipped, so a key is missing). They crash with KeyError and are recorded as crash, never as assert. That shows no fixture depends on a silent default.

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat 9849015~1 9849015 -- . ':!work' ':!logs'`: templates/build-plan.md | 1 +, tests/test_agent_tools.py | 11 +++; no TRIGGER or TRIGGER_DIRS file)

## Recurring issues checked (step 0)
Recurring issues checked: RI-001, RI-014, RI-002, RI-012, RI-015, RI-008, RI-009, RI-006, RI-010, RI-007
- RI-001 (ESCALATED): no window or filter rule. Every count is re-measured (above), and none is asserted as "always".
- RI-014 (OPEN): no git or clone-depth path. The template hunk is a paste only.
- RI-002 (GUARDED): this is the root cause of the item. I3b, I3c and B5 no longer return a tool set on files both loaders reject. No default was added (diff grep 0).
- RI-012 (GUARDED): sc2 sits next to sc1, and sc4 next to sc3/sc5. Kills are compared on hook node ids, not on substrings. There is no new text classifier.
- RI-015 (GUARDED): every probe and mutant run used PYTHONDONTWRITEBYTECODE=1 plus a fresh PYTHONPYCACHEPREFIX, and the `True <pyc dir>` env line is shown above (this item is one of the 3 A1 watches; held).
- RI-008: python3.11 py_compile ok, and the oldest-Python test passed.
- RI-009: everything ran in my own mkdtemp worktrees. No stash, and the main checkout was not switched.
- RI-006/RI-010: the counts are copied from tool output, and the log line is written with `--log`.
- RI-007: Scope FULL. I1, I2 and I3 all ran in order.
- RI-003, RI-004, RI-005, RI-011 and RI-013 do not apply.

## Pipeline line (step 2)
check_pipeline line: `114: awaiting A1 (FULL)` (run after 06, 07 and the --log line were written; exit 1 only from `I3 FAIL: 117`, item 071; SKIPPED, INCOMPLETE, UNCOMMITTED STEP, UNTRACKED CHANGE: none)

## Sent back / sent to Audit
PASS, round 1. Nothing is sent back. Sent to audit: yes (work/114/07-audit-task.md).
