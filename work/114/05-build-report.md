# 05 Build report - 114
Scratch dir: /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-114-r1-kt88_azd

Base: ffdabc8 (daily-fixes/2026-11-27, after 117's I2 commit), stacked on PR #40 (RULES BRANCH). During the build HEAD moved to 7418402 (127a4bc R3 115, 80d85f4 I1 116, 7418402 I3 117 FAIL). `git diff --stat ffdabc8 HEAD -- . ':!work' ':!logs'` is empty, so B still holds. One worktree, `wt`, was made with `git worktree add --detach` inside the scratch dir above, at 127a4bc. The post-T1 tests/test_agent_tools.py was copied into it, and all mutants ran there only. Each row was restored from the original bytes and sha256-checked (last runner line below). I ran no `git stash` and did not switch the main checkout. I did not touch other items' files (work/115, work/116, work/117).

## Changes made (file: what changed)
- tests/test_agent_tools.py: 8 entries added to `CASES` right after `k4_reopened_level_map`, before the closing `}`. The texts and expectations are word for word from 04 Files 1: sc1 INDENT(5), sc2 {Read, Write}, sc3 SEQ_LEVEL(4), sc4 {Read, Write}, sc5 SEQ_LEVEL(6), sc6/sc7/sc8 {Read, Write}. The 3 longer entries wrap as in L690-L699, and the longest new line is under the file's existing 113-column maximum. `_frontmatter_error`, `_node`, the constants and the module docstring are unchanged. No `.get(` or default was added (`git diff -U0 | grep -E "\.get\(|setdefault|..."`: no hit).
- templates/build-plan.md: one line added under `## Guardrail tests`, right after `- Missing inputs:`, word for word from 04 Files 2. This needs the person's OK in PR review.

File counts:
```
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^??'
0
$ git status --porcelain -uall -- . ':!work' ':!logs' | grep -c '^ M'
2
```

T4 hunk (`git diff templates/build-plan.md`): one line added, none removed.
```
@@ -11,4 +11,5 @@ A check that another branch adds X (a caller, a key, a rule) counts only the lin
 ## Guardrail tests
 - Feasibility: <rule> → <test pinning its count>
 - Missing inputs: <input> → <absent-case test>
+- Compound checks: <check, file:line> → one mutant per conjunct, each with the fixture it fails (assert or crash), or equivalent: <reason> (item 114)
 ## Expected result
```

## Connectivity check
- [x] every new function/rule is used: no new function. The 8 CASES are collected by `test_agent_tools_parser` through `sorted(CASES)`, and all 8 ran (T1: 181 passed). The template line is read by I1 when filling `## Guardrail tests`. 04 already applies it to this item.
- [x] every input has a source, every output has a consumer: each CASE's input is its `_fm(...)` text, and its outputs are asserted by `test_agent_tools_parser`. The kill table and probe table below are for I3 (who re-runs the probe and must get the same table) and for A1. A1 also gets the D3 follow-up below.
- [x] every branch ends in a defined result: each fixture expects either a named error (`INDENT.format(5)`, `SEQ_LEVEL.format(4)`, `SEQ_LEVEL.format(6)`) or the tool set {Read, Write}. The mutant runner exits 2 ("matches N times") when a before-string count is not 1, and it asserts on a failed restore. Neither happened.
- [x] no leftover TODOs or unused files: `git diff | grep -c TODO` → 0. The probe, runner and pytest plugin are in the scratch dir only and are not repo files.
- Missing-data grep (`grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/`): 38 hits, all in existing code. None is new or changed, because the diff touches no ccbot/ file. The two patterns the grep can't see (014) are also absent: the diff adds no dataclass field and no `>`/`<` comparison.

## Test output (pasted, not summarized)
T0 base, before any edit, at ffdabc8. `python3 -m pytest -q`, last lines:
```
1131 passed, 1 skipped in 115.54s (0:01:55)
```
B = 1131 passed, 1 skipped. `python3 -m pytest -q tests/test_agent_tools.py` → `173 passed in 0.09s`, which equals 04 (no Deviation).

T1, after step 1 (`python3 -m pytest -q tests/test_agent_tools.py`):
```
181 passed in 0.16s
```

T4 (`python3 -m pytest -q tests/test_pipeline_check.py -k rules_branch_template_line`):
```
2 passed, 596 deselected in 0.08s
```

T5, full suite after the build. `python3 -m pytest -q`, last lines:
```
tests/test_pipeline_check.py:239: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1138 passed, 1 skipped in 111.49s (0:01:51)
```
Suite: 1 failed, 1138 passed, 1 skipped in 111.49s (0:01:51)

The one failure is expected (item 071) and is not a defect of this build. 117's I3 FAIL step file was committed in 7418402 while I was building. `python3 scripts/check_pipeline.py` exits 1, and its only failing line is `I3 FAIL: 117`. Every other line reads none: SKIPPED, INCOMPLETE, UNCOMMITTED STEP, STASH, UNTRACKED CHANGE, LOG TIME. 114 shows `in progress (FULL: next 05)`. 1138 + 1 = 1139 = B + 8: the 8 new tests pass, and the failing test passed at base. `test_no_shell_agents_leave_commands_to_orchestrator` → `1 passed in 0.02s`, so the real tree is unchanged.

T6: `python3.11 -m py_compile tests/test_agent_tools.py` → exit 0.

T2, PyYAML probe (information only, run after T1).
The probe imports `CASES` from the post-T1 file and loads, for each sc id, the lines between the `---` lines (TOOLS line included). It does the same for the D3 info shape `hooks:` / `- |` / ` x` / TOOLS. Runs: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso2 probe.py isolated`; (ii) `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc_probe2 python3 probe.py usersite`.

| Fixture | Test result | Expected YAML | 6.0.1 SafeLoader (pure, `-I`) | 6.0.1 CSafeLoader | 6.0.3 SafeLoader | 6.0.3 CSafeLoader (libyaml) | Match |
|---|---|---|---|---|---|---|---|
| sc1 | INDENT(5) | raises | ParserError (expected <block end>, but found '<scalar>') | not measured (CSafeLoader absent, 6.0.1) | ParserError (expected <block end>, but found '<scalar>') | ParserError (did not find expected key) | yes |
| sc2 | {Read, Write} | loads | loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| sc3 | SEQ_LEVEL(4) | raises | ScannerError (could not find expected ':') | not measured (CSafeLoader absent, 6.0.1) | ScannerError (could not find expected ':') | ScannerError (could not find expected ':') | yes |
| sc4 | {Read, Write} | loads | loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| sc5 | SEQ_LEVEL(6) | raises | ScannerError (could not find expected ':') | not measured (CSafeLoader absent, 6.0.1) | ScannerError (could not find expected ':') | ScannerError (could not find expected ':') | yes |
| sc6 | {Read, Write} | loads | loads {'a': 'b - x', 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| sc7 | {Read, Write} | loads | loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| sc8 | {Read, Write} | loads | loads {'hooks': ['a b'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | same | same | yes |
| info D3 (` x`) | INDENT(4) | info only | loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | not measured (CSafeLoader absent, 6.0.1) | same | same | info |

Rule D-P: all 8 verdicts match in both interpreters, and 6.0.1 agrees with 6.0.3 on every shape, so there is no stop. The `hooks:` forms of sc2 and sc4 load as 03 predicted (`{'hooks': ['x\nb\n']}`, inner list `['a', 'b']`). Probe input, loader and version were not edited.

Output (i), as printed:
```
run isolated yaml 6.0.1 with_libyaml False file /usr/lib/python3/dist-packages/yaml/__init__.py dont_write_bytecode True pycache_prefix /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-114-r1-kt88_azd/iso2
sc1_block_item_dedent | fm 'hooks:\n- |\n  x\n b\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 5 (item 106) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc2_block_item_content_col | fm 'hooks:\n- |\n  x\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc3_nested_item_then_plain | fm 'hooks:\n- - a\n  b\ntools: Read, Write\n' | test [] non-item line at a list's dash column on frontmatter line 4 (item 111) | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc4_nested_item_then_item | fm 'hooks:\n- - a\n  - b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc5_stale_kind_relanded | fm 'hooks:\n  a: v\nname:\n- - x\n  b\ntools: Read, Write\n' | test [] non-item line at a list's dash column on frontmatter line 6 (item 111) | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc6_plain_under_key_then_dash | fm 'a:\n  b\n  - x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'a': 'b - x', 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc7_empty_item_then_key | fm 'hooks:\n-\n  b: c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
sc8_item_then_one_col | fm 'hooks:\n- a\n b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['a b'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
info_D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106) | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: not measured (CSafeLoader absent, 6.0.1)
```
Output (ii), as printed:
```
run usersite yaml 6.0.3 with_libyaml True file /root/.local/lib/python3.13/site-packages/yaml/__init__.py dont_write_bytecode True pycache_prefix /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-114-r1-kt88_azd/pyc_probe2
sc1_block_item_dedent | fm 'hooks:\n- |\n  x\n b\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 5 (item 106) | SafeLoader: ParserError (expected <block end>, but found '<scalar>') | CSafeLoader: ParserError (did not find expected key)
sc2_block_item_content_col | fm 'hooks:\n- |\n  x\n  b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\nb\n'], 'tools': 'Read, Write'}
sc3_nested_item_then_plain | fm 'hooks:\n- - a\n  b\ntools: Read, Write\n' | test [] non-item line at a list's dash column on frontmatter line 4 (item 111) | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: ScannerError (could not find expected ':')
sc4_nested_item_then_item | fm 'hooks:\n- - a\n  - b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [['a', 'b']], 'tools': 'Read, Write'}
sc5_stale_kind_relanded | fm 'hooks:\n  a: v\nname:\n- - x\n  b\ntools: Read, Write\n' | test [] non-item line at a list's dash column on frontmatter line 6 (item 111) | SafeLoader: ScannerError (could not find expected ':') | CSafeLoader: ScannerError (could not find expected ':')
sc6_plain_under_key_then_dash | fm 'a:\n  b\n  - x\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'a': 'b - x', 'tools': 'Read, Write'} | CSafeLoader: loads {'a': 'b - x', 'tools': 'Read, Write'}
sc7_empty_item_then_key | fm 'hooks:\n-\n  b: c\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': [{'b': 'c'}], 'tools': 'Read, Write'}
sc8_item_then_one_col | fm 'hooks:\n- a\n b\ntools: Read, Write\n' | test ['Read', 'Write'] None | SafeLoader: loads {'hooks': ['a b'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['a b'], 'tools': 'Read, Write'}
info_D3 | fm 'hooks:\n- |\n x\ntools: Read, Write\n' | test [] indent matches no open level on frontmatter line 4 (item 106) | SafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'} | CSafeLoader: loads {'hooks': ['x\n'], 'tools': 'Read, Write'}
```

T3, kill table. It ran on the scratch worktree `wt` only, from the post-T1 file (sha256 876cc61b...fb75ff). For each row the runner (`<scratch>/tools/mut.py`):
- asserts the before string matches exactly once (exit 2 otherwise);
- writes the after string into a fresh copy;
- runs `python3 -m pytest -q -p no:cacheprovider -p killplug tests/test_agent_tools.py` with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX made by mkdtemp for that row, and asserts the child's `sys.dont_write_bytecode, sys.pycache_prefix` line equals `True <that dir>` before pytest runs;
- restores the bytes and asserts the sha256 matches.

Failed ids and exception types come from a pytest hook (`killplug.pytest_runtest_makereport`: `item.nodeid` and `call.excinfo.type.__name__`), not from matching output text (RI-012). Expected short names are mapped to exactly one CASES key (`k == p or k.startswith(p + "_")`, asserted unique), and the comparison is on those full ids.

Env check (RI-015), as printed:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-114-r1-kt88_azd/pyc-envcheck python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-114-r1-kt88_azd/pyc-envcheck
```
The runner prints the same check for each row's own dir. The BUILD row's dir is shown as `ENV True .../pyc-BUILD-j2o0yfix` in the output below.

Source strings, word for word from 03 "Step 3 mutants" (for 115's I1, D5). Indentation is as in the file. S7 is the two-line pair `stack.pop()` / `last_open[ind] = True if dash else op` at 20 spaces, replaced by the second line only.

| Id | Before → After | Must fail (03) | Failed (measured) | Outcome | pytest line |
|---|---|---|---|---|---|
| I3b | `if dash and not op and not sb and not is_key:` → `if dash and not op and not is_key:` | sc1 | sc1_block_item_dedent | assert | 1 failed, 180 passed in 0.13s |
| I3c | `prev = (dash[-1], False)` → `prev = (dash[0], False)` | sc3, sc5 | sc3_nested_item_then_plain, sc5_stale_kind_relanded | assert | 2 failed, 179 passed in 0.13s |
| B5 | `kind[lv] = "seq" if lv in dash else` → `... if lv in dash and lv == ind else` | sc3, sc5 | sc3_nested_item_then_plain, sc5_stale_kind_relanded | assert | 2 failed, 179 passed in 0.12s |
| I3e | `("map" if lv == col and is_key else None)` → `("map" if lv == col else None)` | sc6 | sc6_plain_under_key_then_dash | assert | 1 failed, 180 passed in 0.11s |
| B1 | `if dash and not op and not sb and not is_key:` → `if dash and not sb and not is_key:` | sc7 | sc7_empty_item_then_key | assert | 1 failed, 180 passed in 0.11s |
| B2 | `prev = (dash[-1], False)` → `prev = (dash[-1] + 1, False)` | sc8 | sc8_item_then_one_col | assert | 1 failed, 180 passed in 0.11s |
| B3 | `if landed and not dash and kind[ind] == "seq":` → `if landed and kind[ind] == "seq":` | d_yaml_list, q23, s3, s7, y2, y7, sc4 | exactly those 7 | assert | 7 failed, 174 passed in 0.18s |
| S1 | `landed = bool(stack) and stack[-1] == ind` → `landed = stack[-1] == ind` | b_no_tools_line (+ most) | 138, incl. b_no_tools_line | crash (IndexError) | 138 failed, 43 passed in 2.65s |
| S2 | `if landed and not dash and kind[ind] == "seq":` → `if not dash and kind[ind] == "seq":` | b_no_tools_line (+ most) | 138, incl. b_no_tools_line | crash (KeyError) | 138 failed, 43 passed in 2.56s |
| S3 | same before → `if landed and not dash:` | k4, s6, y6 (+ most) | 57, incl. k4, s6, y6 | assert | 57 failed, 124 passed in 0.62s |
| S4 | `if landed and dash and kind[ind] == "map" and not last_open[ind]:` → `if dash and kind[ind] == "map" and not last_open[ind]:` | er1 | 18, incl. er1 | crash (KeyError) | 18 failed, 163 passed in 0.43s |
| S5 | same before → `if landed and dash and not last_open[ind]:` | d_yaml_list | 7, incl. d_yaml_list (+ s3, s7, sc4, sc6, y2, y7) | assert | 7 failed, 174 passed in 0.21s |
| S6 | `last_open[ind] = True if dash else op` → `last_open[ind] = True` | k2 | k2_item_after_reset_key | assert | 1 failed, 180 passed in 0.12s |
| S7 | `stack.pop()` + `last_open[...]` pair → second line only | none | none | equivalent: the stack keeps the same distinct values in the same order; every read is `stack[-1]` after popping all values > `ind` | 181 passed in 0.10s |
| S8 | `if not (landed and lv == ind):` → `if lv != ind:` | nk7, v18, v19 | 66, incl. nk7, v18, v19 | crash (KeyError) | 66 failed, 115 passed in 1.23s |
| S9 | same before → `if not landed:` | sc1-sc4 crash, sc5 assert | sc1, sc2, sc3, sc4 KeyError; sc5 AssertionError | crash (KeyError) + assert | 5 failed, 176 passed in 0.19s |
| S10 | `kind[lv] = "seq" if lv in dash else ("map" if lv == col and is_key else None)` → `kind[lv] = "map" if lv == col and is_key else None` | er1, sc3, sc5 | exactly those 3 | assert | 3 failed, 178 passed in 0.14s |
| S11 | `("map" if lv == col and is_key else None)` → `("map" if is_key else None)` | none | none | equivalent: every level is in `dash` or equals `col` (L114, L270-L271, L364) | 181 passed in 0.10s |
| S12 | `last_open[lv] = op` → `last_open[lv] = True` | d3 | d3_item_after_scalar_key | assert | 1 failed, 180 passed in 0.11s |
| S13 | `last_open[lv] = op` → `last_open[lv] = False` | s6, nk7 | 18, incl. s6, nk7 | assert | 18 failed, 163 passed in 0.30s |
| S14 | `if dash and not op and not sb and not is_key:` → `if not op and not sb and not is_key:` | v8 | 5, incl. v8 (+ s_no_space, sc1, sc2, sc6) | crash (IndexError) | 5 failed, 176 passed in 0.20s |
| S15 | `prev = (dash[-1], False)` → `prev = (dash[-1], op)` | none | none | equivalent: `op` is False inside the branch (L380) | 181 passed in 0.10s |
| S16 | `prev = (dash[-1], False)` → `prev = (dash[-1], True)` | g1, g2, g4 | g1, g2, g4 + sc8 | assert | 4 failed, 177 passed in 0.15s |

Result against 03 step 3:
- (a) All 6 survivors are killed, and each fails exactly its listed ids: I3b {sc1}; I3c and B5 {sc3, sc5}; I3e {sc6}; B1 {sc7}; B2 {sc8}. No Deviation.
- (b) For B3 and S1-S16, every listed id is in the failed set, and every outcome type matches 03. Extra ids are recorded above and are not Deviations.
- (c) S7, S11 and S15 fail 0 tests, so all three are equivalent with 03's reasons.
- (d) No non-equivalent row has 0 failed.
- Count: 21 of 24 rows killed, 3 equivalent.

(e) 111/06 mutants re-run on the post-T1 file. The forms follow 111/03 step 5 and 111/04 L99-L106:
- M82: R-A `if` → `if False:`
- M83: `return SEQ_LEVEL.format(n)` → `pass`
- M84: `return MAP_ITEM.format(n)` → `pass`
- M85: the landing `last_open[ind] = ...` line → `pass`
- M86: `last_open[ind] = op`
- M87: `kind.setdefault(lv, ...)`
- M88: the `kind[lv] = ...` line moved above the `if not (landed and lv == ind):` guard
- M73: the INDENT `if` → `if False:`
- M74: `levels = sorted({ind, col})`
- M75: `if popped and not stack:`

| Mutant | 111/06 list (all still fail) | New ids | 03 Self-check 20 prediction | pytest line |
|---|---|---|---|---|
| M82 | g1, g2, g4 | sc8 | +sc8 | 4 failed, 177 passed in 0.15s |
| M83 | er1 | sc3, sc5 | +sc3, sc5 | 3 failed, 178 passed in 0.14s |
| M84 | d3, k2 | none | none | 2 failed, 179 passed in 0.13s |
| M85 | k2, nk6 | none | none | 2 failed, 179 passed in 0.12s |
| M86 | nk6, v19 | none | none | 2 failed, 179 passed in 0.12s |
| M87 | k4 | sc5 | +sc5 | 2 failed, 179 passed in 0.14s |
| M88 | g3, k2, nk7, nk12, s6, v18, v19 | sc2, sc4, sc7, sc8 | +sc2, sc4, sc7, sc8 | 11 failed, 170 passed in 0.23s |
| M73 | s1, s2, s4, s5 | sc1 | not in 03 (recorded) | 5 failed, 176 passed in 0.16s |
| M74 | s7 | sc3, sc4, sc5 | not in 03 (recorded) | 4 failed, 177 passed in 0.14s |
| M75 | s1, s2, s4 | sc1 | not in 03 (recorded) | 4 failed, 177 passed in 0.14s |

Every 111/06 id still fails. Each new id that 03 predicted appears exactly. The M73-M75 additions are recorded only.

Runner output, whole, as printed (`PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=<scratch>/pyc-outer python3 tools/mut.py <scratch>`):
```
ENV True /tmp/claude-0/-home-claude/e0f4fa25-30b2-58a4-9220-ff704c8bbe2e/scratchpad/i2-114-r1-kt88_azd/pyc-BUILD-j2o0yfix
BUILD: 181 passed in 0.11s | failed: -
I3b: 1 failed, 180 passed in 0.13s | n_failed 1 | exc ['AssertionError'] | missing - | extra -
    AssertionError: sc1_block_item_dedent
I3c: 2 failed, 179 passed in 0.13s | n_failed 2 | exc ['AssertionError'] | missing - | extra -
    AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded
B5: 2 failed, 179 passed in 0.12s | n_failed 2 | exc ['AssertionError'] | missing - | extra -
    AssertionError: sc3_nested_item_then_plain sc5_stale_kind_relanded
I3e: 1 failed, 180 passed in 0.11s | n_failed 1 | exc ['AssertionError'] | missing - | extra -
    AssertionError: sc6_plain_under_key_then_dash
B1: 1 failed, 180 passed in 0.11s | n_failed 1 | exc ['AssertionError'] | missing - | extra -
    AssertionError: sc7_empty_item_then_key
B2: 1 failed, 180 passed in 0.11s | n_failed 1 | exc ['AssertionError'] | missing - | extra -
    AssertionError: sc8_item_then_one_col
B3: 7 failed, 174 passed in 0.18s | n_failed 7 | exc ['AssertionError'] | missing - | extra -
    AssertionError: d_yaml_list q23_doc_mcp_example s3_compact_map_in_list s7_nested_dash_levels sc4_nested_item_then_item y2_blank_in_list y7_disallowed_blank
S1: 138 failed, 43 passed in 2.65s | n_failed 138 | exc ['IndexError'] | missing - | extra ['c1_tools_continuation_key', 'c2_tools_item_continuation_key', 'c3_disallowed_continuation_key', 'c4_flag_cleared_by_key', 'c5_tools_col0_item_continuation', 'c_empty_tools', 'd3_item_after_scalar_key', 'd_yaml_list', 'e_disallowed_bash', 'er1_key_at_item_dash', 'f1_tools_item_indents', 'f_bash_specifier', 'g1_item_scalar_then_key', 'g2_indented_item_scalar_then_key', 'g3_item_scalar_continuation', 'g4_quoted_item_then_key', 'g_flow_list_bash', 'h_flow_list', 'i1_double_quoted', 'i2_block_single_quoted', 'j1_stray_bracket', 'j2_comment', 'j3_unclosed', 'k2_item_after_reset_key', 'k4_reopened_level_map', 'k_paren_comma', 'l_duplicate', 'm_disallowed_flow', 'nk12_indented_comment_then_item', 'nk13_space_hash_in_key', 'nk15_hash_inside_key', 'nk1_plain_word', 'nk2_plain_word_last', 'nk3_item_after_scalar', 'nk4_map_item_after_scalar', 'nk5_indicator_key', 'nk6_tools_col0_list', 'nk7_item_after_empty_key', 'nk8_item_after_nested_map', 'nk9_tools_blank_then_item', 'p10_closed_sq_comment', 'p12_plain_inner_quote', 'p13_doc_hooks_example', 'p14_nested_open_quote', 'p3_tab_block_list', 'p4_bare_dash', 'p7_open_quote_last_line', 'p9_closed_quoted_colon', 'q13_flow_next_line', 'q15_item_open_map', 'q18_dash_tab', 'q21_mid_value_amp', 'q22_quoted_amp', 'q23_doc_mcp_example', 'q24_closed_flow_comment', 'q25_open_flow_last_line', 'q26_disallowed_open', 'q27_doc_end_marker', 'q28_doc_start_marker', 'q29_mid_value_markers', 'q30_marker_prefix_text', 'q31_mid_value_bracket', 'q5_item_anchor', 'q6_item_open_quote', 'q_capital_key', 'r_whole_quoted', 's1_map_dedent_between', 's2_tools_list_dedent', 's3_compact_map_in_list', 's4_dedent_off_level', 's5_indented_first_line', 's6_list_at_key_indent', 's7_nested_dash_levels', 's_no_space', 'sc1_block_item_dedent', 'sc2_block_item_content_col', 'sc3_nested_item_then_plain', 'sc4_nested_item_then_item', 'sc5_stale_kind_relanded', 'sc6_plain_under_key_then_dash', 'sc7_empty_item_then_key', 'sc8_item_then_one_col', 't1_unbalanced', 't2_two_parens', 'tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator', 'tests/test_agent_tools.py::test_tree_problems[n0_baseline]', 'tests/test_agent_tools.py::test_tree_problems[n10_anchor_description]', 'tests/test_agent_tools.py::test_tree_problems[n11_open_flow]', 'tests/test_agent_tools.py::test_tree_problems[n12_no_key_line]', 'tests/test_agent_tools.py::test_tree_problems[n13_value_colon]', 'tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash]', 'tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash]', 'tests/test_agent_tools.py::test_tree_problems[n3_monitor]', 'tests/test_agent_tools.py::test_tree_problems[n4_lower_bash]', 'tests/test_agent_tools.py::test_tree_problems[n5_file_missing]', 'tests/test_agent_tools.py::test_tree_problems[n7_body_line]', 'tests/test_agent_tools.py::test_tree_problems[n8_quoted_description]', 'tests/test_agent_tools.py::test_tree_problems[n9_tab_list]', 'u_empty_entry', 'v10_block_folded_indicators', 'v12_block_ends', 'v14_key_1024', 'v15_key_1025_after_key', 'v16_key_1025_indented', 'v17_key_1024_indented', 'v18_comment_key_then_item', 'v19_spec_two_comments', 'v20_comment_key_then_map', 'v21_tools_comment_then_item', 'v22_tools_entry_colon', 'v24_gt_inside_value', 'v25_bar_inside_value', 'v26_dash_key_continuation', 'v3_nested_value_colon', 'v4_colon_in_comment', 'v5_url_colon', 'v6_continuation_colon', 'v7_continuation_plain', 'v8_open_parent_plain', 'v9_block_literal', 'v_empty_flow', 'w11_tab_in_block_content', 'w12_tab_in_comment_line', 'w4_tab_in_continuation', 'w5_tab_in_item', 'w7_tab_in_quote', 'w8_tab_in_comment', 'w_miscased_disallowed', 'x_block_scalar', 'y1_continuation', 'y2_blank_in_list', 'y3_comment_first', 'y4_indented_plain', 'y5_inline_then_item', 'y6_blank_comment_then_key', 'y7_disallowed_blank', 'z_space_before_colon']
    IndexError: b_no_tools_line c1_tools_continuation_key c2_tools_item_continuation_key c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash f1_tools_item_indents f_bash_specifier g1_item_scalar_then_key g2_indented_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key g_flow_list_bash h_flow_list i1_double_quoted i2_block_single_quoted j1_stray_bracket j2_comment j3_unclosed k2_item_after_reset_key k4_reopened_level_map k_paren_comma l_duplicate m_disallowed_flow nk12_indented_comment_then_item nk13_space_hash_in_key nk15_hash_inside_key nk1_plain_word nk2_plain_word_last nk3_item_after_scalar nk4_map_item_after_scalar nk5_indicator_key nk6_tools_col0_list nk7_item_after_empty_key nk8_item_after_nested_map nk9_tools_blank_then_item p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p14_nested_open_quote p3_tab_block_list p4_bare_dash p7_open_quote_last_line p9_closed_quoted_colon q13_flow_next_line q15_item_open_map q18_dash_tab q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q25_open_flow_last_line q26_disallowed_open q27_doc_end_marker q28_doc_start_marker q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket q5_item_anchor q6_item_open_quote q_capital_key r_whole_quoted s1_map_dedent_between s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s5_indented_first_line s6_list_at_key_indent s7_nested_dash_levels s_no_space sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col t1_unbalanced t2_two_parens tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator tests/test_agent_tools.py::test_tree_problems[n0_baseline] tests/test_agent_tools.py::test_tree_problems[n10_anchor_description] tests/test_agent_tools.py::test_tree_problems[n11_open_flow] tests/test_agent_tools.py::test_tree_problems[n12_no_key_line] tests/test_agent_tools.py::test_tree_problems[n13_value_colon] tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash] tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash] tests/test_agent_tools.py::test_tree_problems[n3_monitor] tests/test_agent_tools.py::test_tree_problems[n4_lower_bash] tests/test_agent_tools.py::test_tree_problems[n5_file_missing] tests/test_agent_tools.py::test_tree_problems[n7_body_line] tests/test_agent_tools.py::test_tree_problems[n8_quoted_description] tests/test_agent_tools.py::test_tree_problems[n9_tab_list] u_empty_entry v10_block_folded_indicators v12_block_ends v14_key_1024 v15_key_1025_after_key v16_key_1025_indented v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v22_tools_entry_colon v24_gt_inside_value v25_bar_inside_value v26_dash_key_continuation v3_nested_value_colon v4_colon_in_comment v5_url_colon v6_continuation_colon v7_continuation_plain v8_open_parent_plain v9_block_literal v_empty_flow w11_tab_in_block_content w12_tab_in_comment_line w4_tab_in_continuation w5_tab_in_item w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed x_block_scalar y1_continuation y2_blank_in_list y3_comment_first y4_indented_plain y5_inline_then_item y6_blank_comment_then_key y7_disallowed_blank z_space_before_colon
S2: 138 failed, 43 passed in 2.56s | n_failed 138 | exc ['KeyError'] | missing - | extra ['c1_tools_continuation_key', 'c2_tools_item_continuation_key', 'c3_disallowed_continuation_key', 'c4_flag_cleared_by_key', 'c5_tools_col0_item_continuation', 'c_empty_tools', 'd3_item_after_scalar_key', 'd_yaml_list', 'e_disallowed_bash', 'er1_key_at_item_dash', 'f1_tools_item_indents', 'f_bash_specifier', 'g1_item_scalar_then_key', 'g2_indented_item_scalar_then_key', 'g3_item_scalar_continuation', 'g4_quoted_item_then_key', 'g_flow_list_bash', 'h_flow_list', 'i1_double_quoted', 'i2_block_single_quoted', 'j1_stray_bracket', 'j2_comment', 'j3_unclosed', 'k2_item_after_reset_key', 'k4_reopened_level_map', 'k_paren_comma', 'l_duplicate', 'm_disallowed_flow', 'nk12_indented_comment_then_item', 'nk13_space_hash_in_key', 'nk15_hash_inside_key', 'nk1_plain_word', 'nk2_plain_word_last', 'nk3_item_after_scalar', 'nk4_map_item_after_scalar', 'nk5_indicator_key', 'nk6_tools_col0_list', 'nk7_item_after_empty_key', 'nk8_item_after_nested_map', 'nk9_tools_blank_then_item', 'p10_closed_sq_comment', 'p12_plain_inner_quote', 'p13_doc_hooks_example', 'p14_nested_open_quote', 'p3_tab_block_list', 'p4_bare_dash', 'p7_open_quote_last_line', 'p9_closed_quoted_colon', 'q13_flow_next_line', 'q15_item_open_map', 'q18_dash_tab', 'q21_mid_value_amp', 'q22_quoted_amp', 'q23_doc_mcp_example', 'q24_closed_flow_comment', 'q25_open_flow_last_line', 'q26_disallowed_open', 'q27_doc_end_marker', 'q28_doc_start_marker', 'q29_mid_value_markers', 'q30_marker_prefix_text', 'q31_mid_value_bracket', 'q5_item_anchor', 'q6_item_open_quote', 'q_capital_key', 'r_whole_quoted', 's1_map_dedent_between', 's2_tools_list_dedent', 's3_compact_map_in_list', 's4_dedent_off_level', 's5_indented_first_line', 's6_list_at_key_indent', 's7_nested_dash_levels', 's_no_space', 'sc1_block_item_dedent', 'sc2_block_item_content_col', 'sc3_nested_item_then_plain', 'sc4_nested_item_then_item', 'sc5_stale_kind_relanded', 'sc6_plain_under_key_then_dash', 'sc7_empty_item_then_key', 'sc8_item_then_one_col', 't1_unbalanced', 't2_two_parens', 'tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator', 'tests/test_agent_tools.py::test_tree_problems[n0_baseline]', 'tests/test_agent_tools.py::test_tree_problems[n10_anchor_description]', 'tests/test_agent_tools.py::test_tree_problems[n11_open_flow]', 'tests/test_agent_tools.py::test_tree_problems[n12_no_key_line]', 'tests/test_agent_tools.py::test_tree_problems[n13_value_colon]', 'tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash]', 'tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash]', 'tests/test_agent_tools.py::test_tree_problems[n3_monitor]', 'tests/test_agent_tools.py::test_tree_problems[n4_lower_bash]', 'tests/test_agent_tools.py::test_tree_problems[n5_file_missing]', 'tests/test_agent_tools.py::test_tree_problems[n7_body_line]', 'tests/test_agent_tools.py::test_tree_problems[n8_quoted_description]', 'tests/test_agent_tools.py::test_tree_problems[n9_tab_list]', 'u_empty_entry', 'v10_block_folded_indicators', 'v12_block_ends', 'v14_key_1024', 'v15_key_1025_after_key', 'v16_key_1025_indented', 'v17_key_1024_indented', 'v18_comment_key_then_item', 'v19_spec_two_comments', 'v20_comment_key_then_map', 'v21_tools_comment_then_item', 'v22_tools_entry_colon', 'v24_gt_inside_value', 'v25_bar_inside_value', 'v26_dash_key_continuation', 'v3_nested_value_colon', 'v4_colon_in_comment', 'v5_url_colon', 'v6_continuation_colon', 'v7_continuation_plain', 'v8_open_parent_plain', 'v9_block_literal', 'v_empty_flow', 'w11_tab_in_block_content', 'w12_tab_in_comment_line', 'w4_tab_in_continuation', 'w5_tab_in_item', 'w7_tab_in_quote', 'w8_tab_in_comment', 'w_miscased_disallowed', 'x_block_scalar', 'y1_continuation', 'y2_blank_in_list', 'y3_comment_first', 'y4_indented_plain', 'y5_inline_then_item', 'y6_blank_comment_then_key', 'y7_disallowed_blank', 'z_space_before_colon']
    KeyError: b_no_tools_line c1_tools_continuation_key c2_tools_item_continuation_key c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash f1_tools_item_indents f_bash_specifier g1_item_scalar_then_key g2_indented_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key g_flow_list_bash h_flow_list i1_double_quoted i2_block_single_quoted j1_stray_bracket j2_comment j3_unclosed k2_item_after_reset_key k4_reopened_level_map k_paren_comma l_duplicate m_disallowed_flow nk12_indented_comment_then_item nk13_space_hash_in_key nk15_hash_inside_key nk1_plain_word nk2_plain_word_last nk3_item_after_scalar nk4_map_item_after_scalar nk5_indicator_key nk6_tools_col0_list nk7_item_after_empty_key nk8_item_after_nested_map nk9_tools_blank_then_item p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p14_nested_open_quote p3_tab_block_list p4_bare_dash p7_open_quote_last_line p9_closed_quoted_colon q13_flow_next_line q15_item_open_map q18_dash_tab q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q25_open_flow_last_line q26_disallowed_open q27_doc_end_marker q28_doc_start_marker q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket q5_item_anchor q6_item_open_quote q_capital_key r_whole_quoted s1_map_dedent_between s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s5_indented_first_line s6_list_at_key_indent s7_nested_dash_levels s_no_space sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col t1_unbalanced t2_two_parens tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator tests/test_agent_tools.py::test_tree_problems[n0_baseline] tests/test_agent_tools.py::test_tree_problems[n10_anchor_description] tests/test_agent_tools.py::test_tree_problems[n11_open_flow] tests/test_agent_tools.py::test_tree_problems[n12_no_key_line] tests/test_agent_tools.py::test_tree_problems[n13_value_colon] tests/test_agent_tools.py::test_tree_problems[n1_flow_list_bash] tests/test_agent_tools.py::test_tree_problems[n2_quoted_bash] tests/test_agent_tools.py::test_tree_problems[n3_monitor] tests/test_agent_tools.py::test_tree_problems[n4_lower_bash] tests/test_agent_tools.py::test_tree_problems[n5_file_missing] tests/test_agent_tools.py::test_tree_problems[n7_body_line] tests/test_agent_tools.py::test_tree_problems[n8_quoted_description] tests/test_agent_tools.py::test_tree_problems[n9_tab_list] u_empty_entry v10_block_folded_indicators v12_block_ends v14_key_1024 v15_key_1025_after_key v16_key_1025_indented v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v22_tools_entry_colon v24_gt_inside_value v25_bar_inside_value v26_dash_key_continuation v3_nested_value_colon v4_colon_in_comment v5_url_colon v6_continuation_colon v7_continuation_plain v8_open_parent_plain v9_block_literal v_empty_flow w11_tab_in_block_content w12_tab_in_comment_line w4_tab_in_continuation w5_tab_in_item w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed x_block_scalar y1_continuation y2_blank_in_list y3_comment_first y4_indented_plain y5_inline_then_item y6_blank_comment_then_key y7_disallowed_blank z_space_before_colon
S3: 57 failed, 124 passed in 0.62s | n_failed 57 | exc ['AssertionError'] | missing - | extra ['c3_disallowed_continuation_key', 'c4_flag_cleared_by_key', 'c_empty_tools', 'd_yaml_list', 'e_disallowed_bash', 'g3_item_scalar_continuation', 'k2_item_after_reset_key', 'l_duplicate', 'm_disallowed_flow', 'nk12_indented_comment_then_item', 'nk15_hash_inside_key', 'nk2_plain_word_last', 'nk6_tools_col0_list', 'nk7_item_after_empty_key', 'p10_closed_sq_comment', 'p12_plain_inner_quote', 'p13_doc_hooks_example', 'p9_closed_quoted_colon', 'q21_mid_value_amp', 'q22_quoted_amp', 'q23_doc_mcp_example', 'q24_closed_flow_comment', 'q26_disallowed_open', 'q29_mid_value_markers', 'q30_marker_prefix_text', 'q31_mid_value_bracket', 's3_compact_map_in_list', 's7_nested_dash_levels', 'sc1_block_item_dedent', 'sc2_block_item_content_col', 'sc4_nested_item_then_item', 'sc5_stale_kind_relanded', 'sc6_plain_under_key_then_dash', 'sc7_empty_item_then_key', 'sc8_item_then_one_col', 'tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator', 'v10_block_folded_indicators', 'v14_key_1024', 'v17_key_1024_indented', 'v18_comment_key_then_item', 'v19_spec_two_comments', 'v20_comment_key_then_map', 'v24_gt_inside_value', 'v25_bar_inside_value', 'v4_colon_in_comment', 'v5_url_colon', 'v7_continuation_plain', 'v8_open_parent_plain', 'v9_block_literal', 'w11_tab_in_block_content', 'w7_tab_in_quote', 'w8_tab_in_comment', 'w_miscased_disallowed', 'y7_disallowed_blank']
    AssertionError: c3_disallowed_continuation_key c4_flag_cleared_by_key c_empty_tools d_yaml_list e_disallowed_bash g3_item_scalar_continuation k2_item_after_reset_key k4_reopened_level_map l_duplicate m_disallowed_flow nk12_indented_comment_then_item nk15_hash_inside_key nk2_plain_word_last nk6_tools_col0_list nk7_item_after_empty_key p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p9_closed_quoted_colon q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q26_disallowed_open q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket s3_compact_map_in_list s6_list_at_key_indent s7_nested_dash_levels sc1_block_item_dedent sc2_block_item_content_col sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator v10_block_folded_indicators v14_key_1024 v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v24_gt_inside_value v25_bar_inside_value v4_colon_in_comment v5_url_colon v7_continuation_plain v8_open_parent_plain v9_block_literal w11_tab_in_block_content w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed y6_blank_comment_then_key y7_disallowed_blank
S4: 18 failed, 163 passed in 0.43s | n_failed 18 | exc ['KeyError'] | missing - | extra ['c2_tools_item_continuation_key', 'd_yaml_list', 'f1_tools_item_indents', 'g2_indented_item_scalar_then_key', 'i2_block_single_quoted', 'k4_reopened_level_map', 'p13_doc_hooks_example', 'p4_bare_dash', 'q23_doc_mcp_example', 's2_tools_list_dedent', 's3_compact_map_in_list', 's4_dedent_off_level', 's7_nested_dash_levels', 'y2_blank_in_list', 'y3_comment_first', 'y4_indented_plain', 'y7_disallowed_blank']
    KeyError: c2_tools_item_continuation_key d_yaml_list er1_key_at_item_dash f1_tools_item_indents g2_indented_item_scalar_then_key i2_block_single_quoted k4_reopened_level_map p13_doc_hooks_example p4_bare_dash q23_doc_mcp_example s2_tools_list_dedent s3_compact_map_in_list s4_dedent_off_level s7_nested_dash_levels y2_blank_in_list y3_comment_first y4_indented_plain y7_disallowed_blank
S5: 7 failed, 174 passed in 0.21s | n_failed 7 | exc ['AssertionError'] | missing - | extra ['s3_compact_map_in_list', 's7_nested_dash_levels', 'sc4_nested_item_then_item', 'sc6_plain_under_key_then_dash', 'y2_blank_in_list', 'y7_disallowed_blank']
    AssertionError: d_yaml_list s3_compact_map_in_list s7_nested_dash_levels sc4_nested_item_then_item sc6_plain_under_key_then_dash y2_blank_in_list y7_disallowed_blank
S6: 1 failed, 180 passed in 0.12s | n_failed 1 | exc ['AssertionError'] | missing - | extra -
    AssertionError: k2_item_after_reset_key
S7: 181 passed in 0.10s | n_failed 0 | exc [] | missing - | extra -
S8: 66 failed, 115 passed in 1.23s | n_failed 66 | exc ['KeyError'] | missing - | extra ['c3_disallowed_continuation_key', 'c4_flag_cleared_by_key', 'c5_tools_col0_item_continuation', 'c_empty_tools', 'd3_item_after_scalar_key', 'd_yaml_list', 'e_disallowed_bash', 'er1_key_at_item_dash', 'g1_item_scalar_then_key', 'g3_item_scalar_continuation', 'g4_quoted_item_then_key', 'k2_item_after_reset_key', 'k4_reopened_level_map', 'l_duplicate', 'm_disallowed_flow', 'nk12_indented_comment_then_item', 'nk15_hash_inside_key', 'nk2_plain_word_last', 'nk6_tools_col0_list', 'nk9_tools_blank_then_item', 'p10_closed_sq_comment', 'p12_plain_inner_quote', 'p13_doc_hooks_example', 'p9_closed_quoted_colon', 'q21_mid_value_amp', 'q22_quoted_amp', 'q23_doc_mcp_example', 'q24_closed_flow_comment', 'q26_disallowed_open', 'q29_mid_value_markers', 'q30_marker_prefix_text', 'q31_mid_value_bracket', 's3_compact_map_in_list', 's6_list_at_key_indent', 's7_nested_dash_levels', 'sc1_block_item_dedent', 'sc2_block_item_content_col', 'sc3_nested_item_then_plain', 'sc4_nested_item_then_item', 'sc5_stale_kind_relanded', 'sc6_plain_under_key_then_dash', 'sc7_empty_item_then_key', 'sc8_item_then_one_col', 'tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator', 'v10_block_folded_indicators', 'v14_key_1024', 'v17_key_1024_indented', 'v20_comment_key_then_map', 'v21_tools_comment_then_item', 'v24_gt_inside_value', 'v25_bar_inside_value', 'v4_colon_in_comment', 'v5_url_colon', 'v7_continuation_plain', 'v8_open_parent_plain', 'v9_block_literal', 'w11_tab_in_block_content', 'w7_tab_in_quote', 'w8_tab_in_comment', 'w_miscased_disallowed', 'y2_blank_in_list', 'y6_blank_comment_then_key', 'y7_disallowed_blank']
    KeyError: c3_disallowed_continuation_key c4_flag_cleared_by_key c5_tools_col0_item_continuation c_empty_tools d3_item_after_scalar_key d_yaml_list e_disallowed_bash er1_key_at_item_dash g1_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key k2_item_after_reset_key k4_reopened_level_map l_duplicate m_disallowed_flow nk12_indented_comment_then_item nk15_hash_inside_key nk2_plain_word_last nk6_tools_col0_list nk7_item_after_empty_key nk9_tools_blank_then_item p10_closed_sq_comment p12_plain_inner_quote p13_doc_hooks_example p9_closed_quoted_colon q21_mid_value_amp q22_quoted_amp q23_doc_mcp_example q24_closed_flow_comment q26_disallowed_open q29_mid_value_markers q30_marker_prefix_text q31_mid_value_bracket s3_compact_map_in_list s6_list_at_key_indent s7_nested_dash_levels sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded sc6_plain_under_key_then_dash sc7_empty_item_then_key sc8_item_then_one_col tests/test_agent_tools.py::test_no_shell_agents_leave_commands_to_orchestrator v10_block_folded_indicators v14_key_1024 v17_key_1024_indented v18_comment_key_then_item v19_spec_two_comments v20_comment_key_then_map v21_tools_comment_then_item v24_gt_inside_value v25_bar_inside_value v4_colon_in_comment v5_url_colon v7_continuation_plain v8_open_parent_plain v9_block_literal w11_tab_in_block_content w7_tab_in_quote w8_tab_in_comment w_miscased_disallowed y2_blank_in_list y6_blank_comment_then_key y7_disallowed_blank
S9: 5 failed, 176 passed in 0.19s | n_failed 5 | exc ['AssertionError', 'KeyError'] | missing - | extra -
    AssertionError: sc5_stale_kind_relanded
    KeyError: sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item
S10: 3 failed, 178 passed in 0.14s | n_failed 3 | exc ['AssertionError'] | missing - | extra -
    AssertionError: er1_key_at_item_dash sc3_nested_item_then_plain sc5_stale_kind_relanded
S11: 181 passed in 0.10s | n_failed 0 | exc [] | missing - | extra -
S12: 1 failed, 180 passed in 0.11s | n_failed 1 | exc ['AssertionError'] | missing - | extra -
    AssertionError: d3_item_after_scalar_key
S13: 18 failed, 163 passed in 0.30s | n_failed 18 | exc ['AssertionError'] | missing - | extra ['c5_tools_col0_item_continuation', 'g1_item_scalar_then_key', 'g3_item_scalar_continuation', 'g4_quoted_item_then_key', 'k2_item_after_reset_key', 'nk12_indented_comment_then_item', 'nk9_tools_blank_then_item', 'sc1_block_item_dedent', 'sc2_block_item_content_col', 'sc3_nested_item_then_plain', 'sc4_nested_item_then_item', 'sc7_empty_item_then_key', 'sc8_item_then_one_col', 'v18_comment_key_then_item', 'v19_spec_two_comments', 'v21_tools_comment_then_item']
    AssertionError: c5_tools_col0_item_continuation g1_item_scalar_then_key g3_item_scalar_continuation g4_quoted_item_then_key k2_item_after_reset_key nk12_indented_comment_then_item nk7_item_after_empty_key nk9_tools_blank_then_item s6_list_at_key_indent sc1_block_item_dedent sc2_block_item_content_col sc3_nested_item_then_plain sc4_nested_item_then_item sc7_empty_item_then_key sc8_item_then_one_col v18_comment_key_then_item v19_spec_two_comments v21_tools_comment_then_item
S14: 5 failed, 176 passed in 0.20s | n_failed 5 | exc ['IndexError'] | missing - | extra ['s_no_space', 'sc1_block_item_dedent', 'sc2_block_item_content_col', 'sc6_plain_under_key_then_dash']
    IndexError: s_no_space sc1_block_item_dedent sc2_block_item_content_col sc6_plain_under_key_then_dash v8_open_parent_plain
S15: 181 passed in 0.10s | n_failed 0 | exc [] | missing - | extra -
S16: 4 failed, 177 passed in 0.15s | n_failed 4 | exc ['AssertionError'] | missing - | extra ['sc8_item_then_one_col']
    AssertionError: g1_item_scalar_then_key g2_indented_item_scalar_then_key g4_quoted_item_then_key sc8_item_then_one_col
M82: 4 failed, 177 passed in 0.15s | n_failed 4 | exc ['AssertionError'] | missing - | extra ['sc8_item_then_one_col']
    AssertionError: g1_item_scalar_then_key g2_indented_item_scalar_then_key g4_quoted_item_then_key sc8_item_then_one_col
M83: 3 failed, 178 passed in 0.14s | n_failed 3 | exc ['AssertionError'] | missing - | extra ['sc3_nested_item_then_plain', 'sc5_stale_kind_relanded']
    AssertionError: er1_key_at_item_dash sc3_nested_item_then_plain sc5_stale_kind_relanded
M84: 2 failed, 179 passed in 0.13s | n_failed 2 | exc ['AssertionError'] | missing - | extra -
    AssertionError: d3_item_after_scalar_key k2_item_after_reset_key
M85: 2 failed, 179 passed in 0.12s | n_failed 2 | exc ['AssertionError'] | missing - | extra -
    AssertionError: k2_item_after_reset_key nk6_tools_col0_list
M86: 2 failed, 179 passed in 0.12s | n_failed 2 | exc ['AssertionError'] | missing - | extra -
    AssertionError: nk6_tools_col0_list v19_spec_two_comments
M87: 2 failed, 179 passed in 0.14s | n_failed 2 | exc ['AssertionError'] | missing - | extra ['sc5_stale_kind_relanded']
    AssertionError: k4_reopened_level_map sc5_stale_kind_relanded
M88: 11 failed, 170 passed in 0.23s | n_failed 11 | exc ['AssertionError'] | missing - | extra ['sc2_block_item_content_col', 'sc4_nested_item_then_item', 'sc7_empty_item_then_key', 'sc8_item_then_one_col']
    AssertionError: g3_item_scalar_continuation k2_item_after_reset_key nk12_indented_comment_then_item nk7_item_after_empty_key s6_list_at_key_indent sc2_block_item_content_col sc4_nested_item_then_item sc7_empty_item_then_key sc8_item_then_one_col v18_comment_key_then_item v19_spec_two_comments
M73: 5 failed, 176 passed in 0.16s | n_failed 5 | exc ['AssertionError'] | missing - | extra ['sc1_block_item_dedent']
    AssertionError: s1_map_dedent_between s2_tools_list_dedent s4_dedent_off_level s5_indented_first_line sc1_block_item_dedent
M74: 4 failed, 177 passed in 0.14s | n_failed 4 | exc ['AssertionError'] | missing - | extra ['sc3_nested_item_then_plain', 'sc4_nested_item_then_item', 'sc5_stale_kind_relanded']
    AssertionError: s7_nested_dash_levels sc3_nested_item_then_plain sc4_nested_item_then_item sc5_stale_kind_relanded
M75: 4 failed, 177 passed in 0.14s | n_failed 4 | exc ['AssertionError'] | missing - | extra ['sc1_block_item_dedent']
    AssertionError: s1_map_dedent_between s2_tools_list_dedent s4_dedent_off_level sc1_block_item_dedent
RESTORED sha256 876cc61bdb8ec8b97fca1da004586868a5e7e41be64ad308e5b4ec0664fb75ff == post-T1 876cc61bdb8ec8b97fca1da004586868a5e7e41be64ad308e5b4ec0664fb75ff
```

## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat`: templates/build-plan.md | 1 +, tests/test_agent_tools.py | 11 +++++++++++; 2 files changed, 12 insertions(+); no ccbot/, config/ or data/ file).

## Deviations from plan
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

1. T5 expected "B + 8 passed, 1 skipped" (1139 passed). Measured: `1 failed, 1138 passed, 1 skipped`. The failure is `test_repo_pipeline_has_no_skipped_items`, and its only cause is `I3 FAIL: 117`: 117's 06 was committed (7418402) during this build. This is the item 071 case, expected and not a defect of this build. 1138 + 1 = B + 8.
2. Not a plan change, recorded for I3: the runner reads failed ids through a pytest hook plugin (`-p killplug`, with its scratch dir on PYTHONPATH) instead of parsing pytest's text. This gives the exception class without substring matching (RI-012). The pytest command is otherwise 04's.
3. M82-M88 and M73-M75: 03/04 give these "in their work/111/06 forms" but not as source strings, and 111's probe111.py is not in the repo. I rebuilt them from 111/03 step 5 and 111/04 L99-L106 (forms listed above). Each still fails every id of its 111/06 list, which is the 04 pass condition.

No other deviation. The plan was followed as written. Nothing needed a send-back: D-P has no mismatch, and no non-equivalent row has 0 failed.

For A1 (03 D3, a follow-up candidate, not fixed here): `hooks:` / `- |` / ` x` / TOOLS gives a false INDENT(4) (test), while both 6.0.1 and 6.0.3, in both loaders, load `{'hooks': ['x\n'], 'tools': 'Read, Write'}` (T2 info row). It fails closed and touches 0 real lines. Options: list it under "Known fail-closed false errors" (115 rewrites that docstring next), or move block content to dash + 1.

## Recurring issues checked
Read logs/recurring-issues.md first. Checked against this output:
- RI-001 (ESCALATED): no filter or window rule. Each count was measured: T0 173 / B 1131+1s; T1 181; 21 of 24 rows killed, 3 equivalent; 6 of 6 survivors killed; 21 frontmatter lines in the real tree (named test passes).
- RI-014 (OPEN): no git or clone-depth path in this change. The `git diff` hunk is a paste only.
- RI-002 (GUARDED): no default added. Crashes are recorded as crash (IndexError/KeyError), never as assert. S9 records both kinds per id.
- RI-012 (GUARDED): sc2 sits next to sc1, and sc4 next to sc3/sc5. Kills are compared on full ids from a hook, not on substrings.
- RI-015 (GUARDED): every probe and mutant run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. The env-check line is pasted, and the runner asserts it per row.
- RI-008 (GUARDED): `python3.11 -m py_compile` exit 0.
- RI-009 (GUARDED): mutants ran in my own mkdtemp dir's worktree. No `git stash`. The main checkout was not switched.
- RI-006/RI-010 (GUARDED): file counts come from the commands above. The log line is written with `--log`, and its tests field is the `Suite:` line.
- RI-003, RI-004, RI-005, RI-007, RI-011 and RI-013 do not apply (no calendar, worked example, hand-off numbers, scope, merge base or realtest path).

RI-001: ESCALATED, unchanged (this item adds no rule; all counts measured)
RI-002: GUARDED, unchanged. Near miss (I3b, I3c, B5 returned tool sets on files both loaders reject) is now closed: each fails a named fixture (sc1; sc3, sc5) on this branch. A1 post-merge probe: same three on main
RI-014: OPEN, unchanged (not touched)
RI-015: GUARDED, held (env line pasted; asserted per row; this item is one of the 3 A1 watches)
