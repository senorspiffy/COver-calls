# 04 Build plan - 115
Fit verdict: FIT

Input: work/115/03-handoff.md (Status: READY; check_handoff PASS, orchestrator 2026-11-27 23:56 UTC). Branch daily-fixes/2026-11-27, stacked on PR #40 (a rules branch). 114 is built on this branch (commit 9849015, work/114/05). 117 is built too (scripts/check_pipeline.py, tests/test_pipeline_check.py; now in round 2). I1 has no shell, so every trace below was done by hand on the file as it stands. I2 confirms each trace by running it.

Fit check:
- Scope. The item is test-only and changes one file, tests/test_agent_tools.py: 1 constant, 19 CASES, the `_frontmatter_error` loop body, and the module docstring. It touches no strategy rule, no order path and no $3k-account input (cash, caps, DTE, delta, dividends). It changes no rule the person follows (001), so no rule text needs an update.
- Post-114 file (D6). 114 changed no parser code. `_frontmatter_error` is still L294-L388, and the body that 03 replaces is still L350-L387. The `in_flow` lines are at L346-L349, `ind = ...` at L350, and the `k = KEY_RE.match(line)` / `prev_open` lines at L386-L387. All of this is exactly as 03 cites it. 114's sc1-sc8 are at L700-L710, the last CASES before `}` at L711. So 03's base holds: 166 CASES + 13 TREE + 2 named = 181 (114/05 T1: `181 passed`). The 19 new CASES go after sc8.
- Ids. No CASE id starts with `nc`, `oc`, `pp` or `kk` (I1 Grep `^    "(nc|oc|pp|kk)\d`: 0). 114's runner maps a short name `p` to the one key with `k == p or k.startswith(p + "_")`. The new ids keep that unique: `pp1` cannot match `p1_dq_multiline`, and `nc1` cannot match the TREE ids `n1_...`, which are in a different dict anyway.
- Other items on the branch:
  - 116 and 118 edit tests/test_pipeline_check.py, scripts/check_pipeline.py and agent-file bodies. Neither touches agent frontmatter (Grep of work/118: no `frontmatter` or `tools:` hit) or this file.
  - 117 adds the `--added` line to templates/build-plan.md. 115 does not need it, because it relies on no other branch's additions.
- sc1-sc8 under the step 3 code. I1 re-traced all 8 on the post-114 file, and each keeps its result:
  - sc1: `- |` sets prev (2, False) and block 2, and `  x` ends the block and lands on 2 (kind None, so no K). ` b` pops to [0], and 0 ≠ 1 gives INDENT(5).
  - sc2: pass.
  - sc3: `  b` lands on seq level 2, so SEQ_LEVEL(4) fires before K.
  - sc4: the item lands on seq, so no MAP_ITEM.
  - sc5: SEQ_LEVEL(6).
  - sc6: P sets prev (0, False), and `  - x` becomes a plain continuation with cont True, so it passes.
  - sc7: `  b: c` is a key that is not landed, so it passes.
  - sc8: ` b` is a continuation with cont True, so it passes.
  This agrees with 03 Self-check 22.
- 114 mutant source strings. Step 3 turns `else: prev = (col, op)` into an `if / elif parent is not None / else` chain, and it adds the K line, the C/P `elif stack:` block, the `cont` lines and `elif t:`. I1 checked every 114/05 before-string (I3b, I3c, B5, I3e, B1, B2, B3, S1-S16) and every 111 M-form against the step 3 code plus the unchanged lines. Each still occurs exactly once, so none needs re-pointing:
  - `if dash and not op and not sb and not is_key:` occurs once. The new `elif` follows it, so M82's `if False:` still falls through to `else` for item lines, where `parent` is None because the line has a dash.
  - `prev = (dash[-1], False)` occurs once. `prev = (parent, False)` is a different string.
  - `if landed and not dash and kind[ind] == "seq":` occurs once. The new K line is `... and not is_key and kind[ind] == "map":`, so it does not match.
  - S7's two-line pair (`stack.pop()` / `last_open[ind] = True if dash else op` at 20 spaces) is still unique.
  - `last_open[lv] = op` is still unique, and `last_open[stack[-1]] = False` does not contain it.
  - The 114 strings are listed in 05, word for word.
- Strings that are NOT unique after step 3, so the new rows must not use them alone:
  - `return NO_KEY.format(n)` occurs 3 times (L335, L337 and K).
  - `cont = False` occurs twice (20 and 12 spaces, and the 12-space form is a substring of the 20-space one).
  - The N4, N7 and K1 strings below therefore use unique two-line pairs.
- 114's survivors under 115 (03 Self-check 28). I1 re-traced the changed killer:
  - I3e (every col level gets kind "map") is no longer killed by sc6, because `  - x` is now a continuation.
  - It is killed by K firing on bare lines that land on a col level: sc1 `  x` → NO_KEY(4), sc2 `  x` → NO_KEY(4), kk2 ` b` → NO_KEY(4) and oc3 `   b` → NO_KEY(5).
  - It is also killed by pp3. There `kind[3]` is "map", so the parent is 3, `   c: d` lands, and the file passes where VALUE(5) is expected.
  - I3b {sc1}, I3c/B5 {sc3, sc5}, B1 {sc7, pp6} and B2 {sc8} were re-traced and agree.
- 114's equivalents under 115. I1 re-checked them, because P adds a `stack[-2]` read and C adds a `stack[-1]` write:
  - S7 (the landing pop removed, so `ind` is duplicated on the stack) stays equivalent.
    - A duplicate comes only from a landed line, and it sits directly under that line's own levels.
    - P reads `stack[-2]` only when `kind[stack[-1]]` is None on a not-landed bare line.
    - If the line before was landed with levels {ind} only and kind None, it was a bare line, so prev = (ind, False). Any deeper next line is then a continuation and never reaches P.
    - If the landed line had two or more levels, `stack[-2]` is one of its own levels (for one dash, `ind` = `dash[-1]`), the same value either way.
    - C writes `last_open[stack[-1]]`, which is the same element either way.
  - S11 stays equivalent: every level is still in `dash` or equals `col`.
  - S15 stays equivalent: `op` is False inside that branch.
  - If any of the three fails a test, that is a Deviation with the run output, not a silent re-label.

## Extra research (with sources)
1. A quoted scalar CAN span lines in YAML. YAML 1.2.1 §2.3 says "All flow scalars can span multiple lines; line breaks are always folded" ([YAML 1.2.1](https://yaml.org/spec/1.2.1/)), and §5.1 says "YAML quoted scalars can" span lines. Rule N's quote case is therefore true only for a quote **closed on its own line**, where `cut` > 0, as 03's code has it. An open multi-line quote never reaches N, because 080 refuses it first (UNCLOSED; p1, p2, p5-p7 keep their results). Plan change: none to the code. The step 4 paragraph says "a quoted or flow value" in a sentence about values that "cannot continue". I2 inserts "closed" so it reads "a closed quoted or flow value". This is a one-word clarification of 03's exact text, and it matches the 111 paragraph's wording ("closed scalar"). Recorded in 05 as the one docstring deviation from 03 step 4, made by I1.
2. Edge case R3 did not list: Rule K also closes `  a #b: c` on a map level. Example: `hooks:` / `  x: y` / `  a #b: c` / TOOLS. KEY_RE cannot read a key through ` #` (L112), and `_plain_colon` cuts at ` #`, so before 115 the line lands on the map level with no error and returns {Read, Write}. After 115, K gives NO_KEY(4), the indented form of 096's nk13. PyYAML reads `a` as a plain scalar ended by a comment, at the mapping's own indent, where a key is required ([PyYAML scanner.py](https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py): `save_possible_simple_key`, `required = not self.flow_level and self.indent == self.column`, 03 row 23). That predicts a raise, UNVERIFIED. Plan change: add it to the step 2 probe as an information row with no expectation (`info_kk_hash`), and have 05 show the test result after step 3. No fixture is added (03 D1 scope).
3. Edge case: `return NO_KEY.format(n)` appears three times and `cont = False` twice after step 3. A mutant runner that asserts "exactly once" would stop on K1, N4 and N7 if 03's prose forms were used as plain strings. Plan change: the exact unique strings in the table below. Each multi-line before-string includes its leading spaces and the `\n` between lines.

## Files to create/change
1. tests/test_agent_tools.py (the only repo file):
   - After `MAP_ITEM = ...` (L467), add:
     `NO_CONT = "line indented under a quoted, flow or comment-ended value on frontmatter line {} (item 115)"`
   - After `sc8_item_then_one_col` (L710), before `}` (L711), add the 19 CASES of 03 step 1, word for word: nc1-nc8, oc1-oc3, pp1-pp6, kk1, kk2. They use 03's ids, `_fm(...)` texts and expectations. Wrap long entries as at L700-L707, and keep every line under the file's 113-column maximum.
   - `_frontmatter_error`:
     - The docstring becomes `"""Return the first frontmatter line the test cannot read on its own (items 080, 087, 096, 104, 106, 111, 115)."""`.
     - Add `cont = True` after `last_open = {}` (L302).
     - Replace L350-L387 with 03's "Step 3 code" block, word for word. The `elif t:` sits at 8 spaces and pairs with L343 `if t and not t.startswith("#"):`.
     - `_node`, `_field`, the 096 column-0 check, the tab/quote/flow checks and the block skip are unchanged.
     - Read `kind`, `last_open` and `stack` with `[]`; no `.get(`, `setdefault` or default is added.
   - Module docstring:
     - (a) In the "Item 111" paragraph, delete from "Known passes of files PyYAML rejects" through "...after a flow scalar item." (L93-L99). The paragraph then ends "...This says nothing about what Claude Code does with such a file."
     - (b) After it, add 03's "Item 115" paragraph, word for word, with one change: "That is a closed quoted or flow value" (Extra research 1). Wrap to the docstring's width.
     - `<versions>` is what step 2 printed (expected "PyYAML 6.0.1 and 6.0.3").

Scratch only (not repo files, not counted): the probe script and the mutant runner, in I2's own scratch dir.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117). Not used by 115 (no cross-branch check).

I2's order:
- T0 Base. Before any edit:
  - Run the full `pytest` and record the line as B. I2 measures B. 117 is in round 2 on this branch, so an `I3 FAIL: 117` or similar red line in `test_repo_pipeline_has_no_skipped_items` at base is recorded as part of B (item 071), not as a defect.
  - Run `pytest tests/test_agent_tools.py` and expect `181 passed`. A different number is a Deviation, and the T1/T3 counts shift by the same amount.
- T1 Step 1, the constant and 19 CASES, with the parser unchanged:
  - `pytest tests/test_agent_tools.py` → `11 failed, 189 passed`.
  - The failed ids must be exactly nc1-nc6, oc1, pp1, pp2, pp3 and kk1. 05 pastes the line and the ids (from the hook, as in 114/05, never from parsing the text).
- T2 Step 2, PyYAML probe, information only. Run it after T1 and before T3, as in 114/05 T2:
  - (i) `python3 -I -B -X pycache_prefix=<scratch>/iso probe.py` (6.0.1, pure).
  - (ii) PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX on the user site (6.0.3, libyaml).
  - Inputs: all 19 fixtures (the lines between the `---` lines, TOOLS included) and the info rows:
    - D5 (a) `hooks:` / `-` / ` b` / ` c: d` / TOOLS
    - D5 (b) `a:` / `  |` / `    t` / `  m` / TOOLS
    - `a:` / `  |` / `    t` / `  m: x` / TOOLS
    - `hooks:` / `- |` / ` x` / TOOLS
    - `info_kk_hash` `hooks:` / `  x: y` / `  a #b: c` / TOOLS (Extra research 2)
  - Record `yaml.__version__` and `__with_libyaml__`. Per loader, record `loads <value>` or `<ExceptionClass> (<problem>)`. Where CSafeLoader is absent, write "not measured (CSafeLoader absent, 6.0.1)".
  - Expected raise: nc1-nc6, oc1, pp1-pp3, kk1. Expected load: nc7, nc8, oc2, oc3, pp4-pp6, kk2.
  - Rule D-P: any mismatch on a fixture, in either interpreter, or 6.0.1 and 6.0.3 disagreeing on a fixture, stops the build, and 03 goes back to R3. The probe input, loader and version are never edited. Info rows have no expectation.
  - 05 pastes both raw outputs and the table.
- T3 Step 3, the parser change:
  - `pytest tests/test_agent_tools.py` → `200 passed`.
  - Then run `agent_tools` on the info rows and paste the results. Expected after the build: D5 (a) {Read, Write}; D5 (b) {Read, Write}; `  m: x` VALUE(5); `- |` / ` x` INDENT(4) (114's D3, unchanged); info_kk_hash NO_KEY(4).
  - If D5 (a) or (b) does not give {Read, Write}, the "Not checked" sentence is wrong. That is a Deviation, and R3 decides the text.
- T4 Step 4, the docstring. 05 pastes `git diff -U0` of the module docstring. I3 compares it with Files 1 (a)/(b) using `ast.get_docstring`, flattened.
- T5 Step 5, the kill table, on a scratch worktree copy only, as 114/05 T3 did:
  - Each before-string must match exactly once (exit 2 otherwise). Each row runs on a fresh copy of the post-T4 file and restores it with a sha256 check.
  - Every row runs with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. 05 pastes the `True <dir>` env-check line (RI-015).
  - Failed ids and exception classes come from the pytest hook.
  - Rows: the 24 new rows below, 114's 24 rows, and the 10 M-forms as in 114/05 (e). Pass criteria are 03 step 5:
    - Each new row fails at least its listed ids with the listed outcome. A different list is a Deviation, with the output.
    - A non-equivalent row with 0 failed → stop, and 03 goes back to R3.
    - N6 is equivalent if 0 fail. If it fails a test, record the kill and correct the reason.
    - 114's six survivors fail at least the 03 Self-check 28 ids.
    - B3, S1-S6, S8-S10, S12-S14, S16 and M82-M88, M73-M75 still fail every id of their 114/05 list. New ids are recorded, not Deviations.
    - S7, S11 and S15 stay equivalent.
- T6. Full `pytest` → B + 19 passed with the same skip count, and the same failures as at base, if any (item 071). `test_no_shell_agents_leave_commands_to_orchestrator` passes (7 files, 21 lines).
- T7. `python3.11 -m py_compile tests/test_agent_tools.py`, where available (RI-008).

New mutant rows, exact strings. "⏎" marks a line break plus the next line's leading spaces, as in the file. The indent is 16 spaces for the structure-branch `if`/`elif` lines, 20 for their bodies, and 8/12 for `elif t:` and its body.

| Id | Before → After | Must fail (03) | Outcome |
|---|---|---|---|
| N1 | `if not cont:⏎(20)return NO_CONT.format(n)` → `if not cont:⏎(20)pass` | nc1-nc6 | assert |
| N2 | `cont = not cut and not COMMENT_CUT_RE.search(line[col:])` → `cont = not cut` | nc2 | assert |
| N3 | same before → `cont = not COMMENT_CUT_RE.search(line[col:])` | nc1, nc3, nc4 | assert |
| N4 | `if COMMENT_CUT_RE.search(t):` → `if False:` | nc5 | assert |
| N5 | `if not in_flow and _plain_colon(t):⏎(20)return VALUE.format(n)⏎(16)if not cont:⏎(20)return NO_CONT.format(n)` → `if not cont:⏎(20)return NO_CONT.format(n)⏎(16)if not in_flow and _plain_colon(t):⏎(20)return VALUE.format(n)` | g4 | assert |
| N6 | `not COMMENT_CUT_RE.search(line[col:])` → `not COMMENT_CUT_RE.search(line)` | none | equivalent: `line[:col]` holds only spaces and dashes. It differs only on an open `- #c` line, whose `prev` is open, so `cont` is reset before it is read (03 row 42) |
| N7 | `elif t:⏎(12)cont = False` → `elif t:⏎(12)pass` | nc6 | assert |
| N8 | `elif t:` → `else:` | nc8 | assert |
| C1 | `last_open[stack[-1]] = False` → `pass` | oc1 | assert |
| C2 | `last_open[stack[-1]] = False` → `last_open.update(dict.fromkeys(stack, False))` | oc2 | assert |
| C3 | `last_open[ind] = True if dash else op` → `last_open[ind] = True if dash else op⏎(20)if stack:⏎(24)last_open[stack[-1]] = False` | oc3 | assert |
| C4 | `elif stack:` → `else:` | b_no_tools_line (+ most) | crash (IndexError) |
| P1 | `elif parent is not None:` → `elif False:` | pp1, pp2, pp3 | assert |
| P2 | `parent = stack[-1] if kind[stack[-1]] is not None else stack[-2]` → `parent = stack[0]` | pp5 | assert |
| P3 | same before → `parent = stack[-1]` | pp3 | assert |
| P4 | `if not dash and not is_key:` → `if not is_key:` | pp6 | assert |
| P5 | `if not dash and not is_key:` → `if not dash:` | s1, s6, oc1 (+ more) | assert |
| P6 | P2's before → `parent = stack[-2]` | pp1 crash (IndexError), pp5 assert | crash + assert |
| P7 | `elif parent is not None:` → `elif parent:` | pp1 | assert |
| K1 | `if landed and not dash and not is_key and kind[ind] == "map":⏎(20)return NO_KEY.format(n)` → `if landed and not dash and not is_key and kind[ind] == "map":⏎(20)pass` | kk1 | assert |
| K2 | `if landed and not dash and not is_key and kind[ind] == "map":` → `if landed and not dash and not is_key:` | kk2, oc3, sc1, sc2 | assert |
| K3 | same before → `if landed and not dash and kind[ind] == "map":` | s6, k4, g3 (+ most) | assert |
| K4 | same before → `if landed and not is_key and kind[ind] == "map":` | s6, nk6, nk7, v19 | assert |
| K5 | same before → `if not dash and not is_key and kind[ind] == "map":` | v8, pp1, sc6 | crash (KeyError) |

Uniqueness of these before-strings in the post-step-3 file (I1 read): every one occurs once.
- N4 (`search(t):`) does not match `_plain_colon`'s `search(text)`.
- P4 and P5 (`if not dash and not is_key:`) do not match inside the K line, which reads `landed and not dash and not is_key and kind`.
- C3's before is S6's string, applied to a fresh copy.
- P1 and P7 share a before-string, as do P2, P3 and P6, and K2-K5. Each row runs on a fresh copy, never stacked.

C3 placement: the clear runs after `last_open[ind] = ...` inside `if landed:`, so `stack[-1]` is the level under `ind` after the pop. oc3 `   b` pops 3 → [0, 2] → L[2] False → `  - y` gives MAP_ITEM(6). Other landed lines in CASES land at 0 (stack empty after the pop) or clear a level no later item lands on (03 Self-check 25).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: NO_CONT constant (D2) and 19 CASES after sc8 | Files 1; T1 |
| Step 1 Feasibility: 11 errors (6 + 1 + 3 + 1) + 8 negatives = 19; BASE `11 failed, 189 passed`; 0 of 21 real lines | T1 (exact ids); T6 (real tree) |
| Step 2: probe on two interpreters, both loaders, info rows | T2 (plus info_kk_hash, Extra research 2) |
| D-P: a probe mismatch stops the build and goes back to R3; inputs never edited | T2 |
| Step 3: `cont = True` before the loop; replace L350-L387; docstring item list | Files 1; T3 (`200 passed`) |
| Step 3 Feasibility: N, C, P and K each select 0 of 21 real lines and 0 of 166 existing CASES | T3 (181 earlier tests keep their result inside `200 passed`); T6 |
| Step 4: docstring (a) delete L93-L99 Known passes, (b) Item 115 paragraph | Files 1; T4. One-word change ("closed"), Extra research 1 |
| Step 4 check: D5 (a)/(b) give {Read, Write} after the build | T3 info rows |
| Step 5: mutants N1-N8, C1-C4, P1-P7, K1-K5 as exact strings | T5 table (strings fixed here) |
| Step 5: 114's survivors re-run, 114/111 rows keep their outcome | T5; Fit check (strings still unique, I3e re-traced) |
| Step 6: full suite B + 19, real-tree test | T6 |
| D1: scope cuts (empty-stack fixture, extra C3 fixture, K quoted/flow) | DROPPED: R3 cut them (C4 crash covers the guard; oc3 kills C3; kk1 + kk2 pin K) |
| D2: error texts reuse VALUE, MAP_ITEM, NO_KEY | Files 1 (only NO_CONT added) |
| D3: no `in_flow` skip for NO_CONT and K | Files 1 (03 code as written; no skip) |
| D4: P parent `stack[-1]` or `stack[-2]`, `is not None` | Files 1; P2, P3, P6, P7 |
| D5: holes (a), (b) documented, not fixed | Files 1 docstring "Not checked"; T2 and T3 info rows. Fixing them: DROPPED: out of scope per D5 (A1 may open a follow-up) |
| D6: re-trace sc1-sc8 and re-anchor mutant strings after 114 | Fit check (8 of 8 unchanged; 0 strings re-pointed; 3 non-unique strings handled) |
| Removed claims 1, 2 (unmeasured PyYAML verdicts) | Not used as facts here; T2 measures them |
| Missing inputs rows (03) | Guardrail tests, Missing inputs |
| Prevention guardrail bullets | T1, T2, T3, T5, T6, Files 1 docstring |
| Rule the person follows (001 slack, tolerance, cap) | none changed: test-only item |
| 114/05 A1 follow-up (`- \|` / ` x` false INDENT) | Not in 03. DROPPED: A1's call (114/05). 115 leaves it undocumented in the docstring; T2/T3 re-measure it as information |

## Guardrail tests
- Feasibility:
  - 19 new CASES (11 error, 8 pass) → `test_agent_tools_parser[nc1..kk2]`. The BASE fails exactly those 11 (T1), and the file total is 200 (T3).
  - 21 of 21 real frontmatter lines → `test_no_shell_agents_leave_commands_to_orchestrator` (T6).
  - 0 of 166 existing CASES change → those 166 stay green within T3's `200 passed`.
- Missing inputs:
  - `prev` None on the first line → unchanged path. Every CASE's first line covers it.
  - `cont` before the first structure line → never read, because a continuation needs `prev`. It is defined only to name the variable, and no default pass comes from it: N1-N8 pin every write.
  - Empty stack in `elif stack:` → C4 crash (IndexError) shows the guard is load-bearing.
  - `kind[stack[-1]]` / `stack[-2]` → read with `[]`. P6 shows the crash form (IndexError on pp1), and K5 shows the KeyError form.
  - PyYAML verdicts → T2. CSafeLoader absent under `-I` → "not measured (CSafeLoader absent, 6.0.1)".
  - Base count B → T0.
  - A before-string that matches 0 or 2+ times → the runner exits 2 and never skips the row (T5).
- Compound checks:
  - The continuation branch, step 3 code lines 2-8 (`ind > prev[0]`, VALUE then NO_CONT, the ` #` clear) → N1, N4, N5.
  - The `cont` assignment (`not cut and not COMMENT_CUT_RE.search(line[col:])`) → N2, N3, and N6 equivalent with the reason in the table.
  - `elif t:` → N7, N8.
  - The C clear → C1, C2, C3, and C4 crash.
  - The P guard (`not dash and not is_key`) and the parent choice → P1-P7.
  - The K line (`landed and not dash and not is_key and kind[ind] == "map"`) → K1-K5, one per conjunct, with K5 a crash (KeyError).
  - The existing L366-L381 conjuncts → 114's rows, re-run in T5.

Recurring issues checked (logs/recurring-issues.md, read first). Open or ESCALATED:
- RI-001 (ESCALATED): each new rule is a line filter, and each count is computed by hand and pinned by a test that runs it. That covers 19 fixtures (11/8), BASE 11 failed (T1), 21 real lines (T6) and 0 of 166 existing CASES changed (T3). Nothing is asserted as "always". I2 measures B; it is not assumed.
- RI-014 (OPEN): no git or clone-depth path. The `git diff` in T4 is a paste only.

Also checked, all GUARDED:
- RI-002: the root cause. No default was added, and crashes are recorded as crash, never as assert.
- RI-012: every new check has a valid-looking negative pinned by a named mutant (nc7/nc8, oc2/oc3, pp4-pp6, kk2). Kills are matched on full ids from the hook.
- RI-015: the env vars and the pasted env line (T5). This item counts toward A1's three-item watch.
- RI-008: T7, no 3.11+ syntax.
- RI-004/005/006: the traces for sc1-sc8, the 19 fixtures' key paths, I3e, C3 and the S7 equivalence were redone above. Totals are left to the scripts.
- RI-007: Scope FULL, all through I1-I3.
- RI-010: the log line is left to the orchestrator.
- RI-003, RI-009, RI-011 and RI-013 do not apply.

## Expected result
- T1: `11 failed, 189 passed`, failing exactly nc1-nc6, oc1, pp1, pp2, pp3 and kk1.
- T2: both builds, fixture verdicts as listed: 11 raise, 8 load. Info rows recorded.
- T3: `200 passed`. Info rows after the build: D5 (a) and (b) {Read, Write}; `  m: x` VALUE(5); `- |` / ` x` INDENT(4); info_kk_hash NO_KEY(4).
- T5:
  - 24 new rows: 23 killed with their listed ids and outcomes, and N6 equivalent.
  - 114's six survivors still killed (I3e now by sc1, sc2, kk2, oc3 and pp3).
  - S7, S11 and S15 still equivalent.
  - Every 114/111 row still fails its listed ids.
- T6: full suite B + 19 passed, same skips. The real tree passes.
- The docstring has no "Known passes" list, names the two "Not checked" holes, and keeps the Claude Code disclaimer.
- One repo file changed: tests/test_agent_tools.py.

Log fields: FIT | 1 files planned
