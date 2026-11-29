# 04 Build plan - 114
Fit verdict: FIT

Input: work/114/03-handoff.md (Status: READY, check_handoff PASS 2026-11-27 23:42 UTC). Branch daily-fixes/2026-11-27, stacked on PR #40 (a rules branch); this plan builds on its rules (111's `_frontmatter_error`, 107's RI-015 env rule, 113's T-RB template line).

Fit check. The item is test-only: 8 new CASES in tests/test_agent_tools.py and one line in templates/build-plan.md. It touches no strategy rule, no order path and no $3k-account input (cash, caps, DTE, delta). It changes no parser code, so the 158 existing CASES, 13 TREE cases and 2 named tests keep their results, and the real-tree test still reads the same 21 frontmatter lines. Nothing already built conflicts with it:
- The 8 ids use the prefix `sc`, which no CASE uses (I1 Grep `"sc\d` over tests/test_agent_tools.py: 0 matches).
- The new CASES follow the existing tuple shape `(text, want_tools, want_error)` (L470-L699, test L704-L713). Error cases use `None, <ERR>.format(n)`. Pass cases use `{"Read", "Write"}, None`.
- `test_rules_branch_template_line[templates/build-plan.md]` (tests/test_pipeline_check.py L6021-L6026) counts only RB_TEMPLATE_LINE, so the new template line cannot break it. No script reads `Guardrail tests` or `Missing inputs:` from the template (I1 Grep of scripts/: 0 matches).
- Build order on this branch: 114, then 115, 117, 116, 118. 115 edits the same test file and may rewrite L380-L381. 03 D5 covers this: 115 keeps sc1-sc8 green and re-anchors the step 3 strings. 117 also adds a line to templates/build-plan.md, after T-RB under `## Tests and checks`. 114's line goes under `## Guardrail tests`, after `Missing inputs:`. The hunks do not overlap, but 117's I2 builds on the file with 114's line in it.

I1 checked every mutant "before" string against the file as it stands. Each matches exactly once in tests/test_agent_tools.py: L366, L367, L369, L373, L376, L377 (including its `("map" ...)` tail), L378, L380 and L381 (I1 Grep; the `last_open[lv] = op` hit is L378 only). I1 also re-traced sc1, sc6, sc7 and sc8, and the kills I3b, I3e, B1 and B2, against L294-L388. All agree with 03 Self-check 2, 7, 8, 9, 10, 13, 14 and 15. I2 confirms every trace by running it.

## Extra research (with sources)
1. MC/DC is the standard name for what this item's guardrail asks for. NIST's glossary (NISTIR 7878) says the criterion requires "each condition has been shown to independently affect the decision outcome" ([NIST CSRC glossary](https://csrc.nist.gov/glossary/term/modified_condition_decision_coverage); also [Wikipedia, MC/DC](https://en.wikipedia.org/wiki/Modified_condition/decision_coverage)). A "drop one conjunct" mutant killed by a fixture is that same check, applied one condition at a time: the fixture is an input where that condition alone flips the decision. This explains the shape of the step 3 table. The rows that delete a conjunct (I3b, B1, B3, S1-S5, S14) are the MC/DC "independence" pairs, and the rows that change a value (I3c, B2, B5, S6, S10, S12, S13, S16) cover the assignment targets that MC/DC does not reach. Plan change: none to 03's template wording. The template line already asks for "one mutant per conjunct". The MC/DC name is given here so A1 can point to it if the person asks why.
2. Edge case R3 left implicit: the kill table must name full pytest node ids. CASES are parametrized via `sorted(CASES)` (L703), so a failure prints as `tests/test_agent_tools.py::test_agent_tools_parser[sc1_block_item_dedent]`. The runner compares the set of failed node ids against the expected list, mapped to the full `test_agent_tools_parser[<id>]` form. A substring match on `sc1` is not used (RI-012: no free-text substring classification).
3. Edge case: I3b, B1 and S14 share the same before string (L380), and I3c, B2, S15 and S16 share theirs (L381). Each mutant is applied to a fresh copy of the post-step-1 file, never stacked. The runner restores the file and asserts that the restored bytes equal the original (a hash compare) before the next row. 03 step 3 says "restores the file"; the byte check makes that restore verifiable.

## Files to create/change
1. tests/test_agent_tools.py: add 8 entries to `CASES`, immediately after `k4_reopened_level_map` (L698-L699), before the closing `}` at L700. Exact entries (03 step 1):
   - `"sc1_block_item_dedent": (_fm("hooks:", "- |", "  x", " b", TOOLS), None, INDENT.format(5))`
   - `"sc2_block_item_content_col": (_fm("hooks:", "- |", "  x", "  b", TOOLS), {"Read", "Write"}, None)`
   - `"sc3_nested_item_then_plain": (_fm("hooks:", "- - a", "  b", TOOLS), None, SEQ_LEVEL.format(4))`
   - `"sc4_nested_item_then_item": (_fm("hooks:", "- - a", "  - b", TOOLS), {"Read", "Write"}, None)`
   - `"sc5_stale_kind_relanded": (_fm("hooks:", "  a: v", "name:", "- - x", "  b", TOOLS), None, SEQ_LEVEL.format(6))`
   - `"sc6_plain_under_key_then_dash": (_fm("a:", "  b", "  - x", TOOLS), {"Read", "Write"}, None)`
   - `"sc7_empty_item_then_key": (_fm("hooks:", "-", "  b: c", TOOLS), {"Read", "Write"}, None)`
   - `"sc8_item_then_one_col": (_fm("hooks:", "- a", " b", TOOLS), {"Read", "Write"}, None)`

   The rules for this file:
   - No change to `_frontmatter_error`, `_node`, the constants or the module docstring (03 D2).
   - No `.get(` or default added anywhere (03 Missing inputs row 1; 111's grep ban).
   - Wrap lines at the file's existing width, with continuation lines aligned as in L690-L699.
2. templates/build-plan.md: under `## Guardrail tests`, directly after the `- Missing inputs: <input> → <absent-case test>` line, add exactly this one line (03 step 4):
   `- Compound checks: <check, file:line> → one mutant per conjunct, each with the fixture it fails (assert or crash), or equivalent: <reason> (item 114)`
   No other template line changes. This needs the person's OK in PR review.

Scratch-only (not repo files, not counted): the PyYAML probe script (step 2) and the mutant runner (step 3), both in I2's own scratch dir.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).

I2's order:
- T0 Base. Run the full `pytest` before any edit and record the line as B (112/113 share the branch; 03 does not give an absolute count). Also run `pytest tests/test_agent_tools.py` and expect `173 passed`. A different number goes in 05 as a Deviation, with the output, and the expected count in T1 becomes that number + 8.
- T1 Step 1. Add the 8 CASES. `pytest tests/test_agent_tools.py` → `181 passed` (03 Self-check 18). All 8 pass on today's parser.
- T2 Step 2, PyYAML probe, information only. Run it after T1, before the step 1 ids are treated as final. Two runs, as in work/111/04-build-plan.md L89-L92:
  - (i) `python3 -I -B -X pycache_prefix=<scratch>/iso probe.py`: system PyYAML 6.0.1, pure Python.
  - (ii) user site, with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX: 6.0.3 with libyaml.

  For each of sc1-sc8:
  - Load the exact frontmatter text: the lines between the `---` lines of the `_fm(...)` string, TOOLS line included.
  - Use `yaml.SafeLoader`, and also `yaml.CSafeLoader` when `yaml.__with_libyaml__`. Where CSafeLoader is absent, write "not measured (CSafeLoader absent, <version>)".
  - Record `yaml.__version__`, `__with_libyaml__` and, per loader, `loads <value>` or `<ExceptionClass> (<problem>)`.

  Also probe `hooks:` / `- |` / ` x` / TOOLS, as information only (03 D3).

  Expected verdicts:

  | Fixture | Expected YAML result |
  |---|---|
  | sc1 | raises |
  | sc2 | loads |
  | sc3 | raises |
  | sc4 | loads |
  | sc5 | raises |
  | sc6 | loads |
  | sc7 | loads |
  | sc8 | loads |

  Rule D-P: any measured verdict that differs, in either interpreter or between 6.0.1 and 6.0.3, stops the build, and 03 goes back to R3. Never edit the probe input, loader or version to fit a prediction. 05 gets the table: fixture, test result, expected, measured per loader and version.
- T3 Step 3, kill table, run on a scratch copy only (never in the repo checkout).
  - Env: PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX for each run. 05 pastes the `True <pyc dir>` env-check line (RI-015).
  - Runner, for each row of 03's "Step 3 mutants" table (24 rows: I3b, I3c, B5, I3e, B1, B2, B3, S1-S16):
    1. Assert the before string occurs exactly once. 0 or 2+ matches fail the runner loudly; the row is never skipped.
    2. Write the after string into a fresh copy of the post-T1 file.
    3. Run `pytest -q -p no:cacheprovider tests/test_agent_tools.py`.
    4. Collect the failed node ids.
    5. Restore the file and assert the bytes equal the post-T1 hash.
  - Per row, 05 records: the failed ids (full node ids), the outcome (`assert` / `crash (<Exception>)` / `equivalent: <reason>` / `survives`) and the whole pytest summary line.
  - Pass criteria are 03 step 3 (a)-(e). The 6 survivors must fail exactly their listed ids:

    | Mutant | Must fail |
    |---|---|
    | I3b | sc1 |
    | I3c | sc3, sc5 |
    | B5 | sc3, sc5 |
    | I3e | sc6 |
    | B1 | sc7 |
    | B2 | sc8 |

    A different list is a Deviation, with the run output.
  - S7, S11 and S15 count as `equivalent` if they fail 0 tests.
  - Any other row with 0 failed → stop, and 03 goes back to R3.
  - Also re-run M82-M88 and M73-M75 in their work/111/06 forms. Each must still fail every id in its 111/06 list. New sc ids are recorded, not counted as Deviations (03 Self-check 20 predicts M82 +sc8, M83 +sc3/sc5, M87 +sc5, M88 +sc2/sc4/sc7/sc8).
- T4 Step 4. Add the template line. `pytest tests/test_pipeline_check.py -k rules_branch_template_line` passes. 05 pastes the `git diff templates/build-plan.md` hunk, which must show exactly one added line and nothing removed.
- T5 Step 5. Full `pytest` → B + 8 passed, 1 skipped. `test_no_shell_agents_leave_commands_to_orchestrator` passes, so the real tree is unchanged: 7 files, 21 frontmatter lines.
- T6. `python3.11 -m py_compile tests/test_agent_tools.py`, where python3.11 is available (RI-008).

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: 8 CASES after k4, no parser/constant/docstring change | Files 1; T1 |
| Step 1 Feasibility: 3 error + 5 pass = 8; 158 of 158 existing CASES unchanged; 21 of 21 real lines | T0 (173), T1 (181), T5 (real-tree test) |
| Step 2: PyYAML probe, two interpreters, both loaders, version and libyaml recorded, D3 info probe | T2 |
| D-P: a probe mismatch stops the build and goes back to R3; inputs never edited | T2 (D-P sentence) |
| Step 3: kill table, exact strings matched once, restore, RI-015 env, per-row outcome | T3; Extra research 2, 3 |
| Step 3 (a)-(e) criteria | T3 |
| Step 3 mutants table (24 rows) | T3 runner, every row |
| Step 4: one template line under Guardrail tests; person's OK | Files 2; T4 |
| Step 5: B + 8 passed, 1 skipped; real tree | T0, T5 |
| D1: all eight fixtures, prefix `sc` | Files 1 (8 entries); Fit check (prefix free) |
| D2: no docstring change | Files 1 (no docstring change) |
| D3: false INDENT(4) on `- \|`/` x` not fixed, pinned or documented; A1 follow-up | T2 info probe only. Fixing it here: DROPPED: out of scope per D3. The A1 follow-up candidate goes in 05 for A1 |
| D4: kill table is the guardrail; template line | T3, T4 |
| D5: 115 keeps sc1-sc8 green, re-runs the 6 survivors from the source strings | Fit check (build order); 05 carries the 24 strings verbatim so 115's I1 can reuse them |
| Removed claim (row 73, `- \|`/`  a: b: c`) | DROPPED: removed by R3 (no PyYAML verdict); not a fixture, not in the docstring |
| Missing inputs rows (03) | Guardrail tests, Missing inputs below |
| Prevention guardrail bullets (request L12) | T1 (fixtures), T2 (probe), T3 (one mutant per sub-condition), T4 (template), T5 (real tree) |
| Rule the person follows (001 slack, tolerance, cap) | none changed: test-only item, no 001 rule text to update |

## Guardrail tests
- Feasibility: this item adds no filter or window rule. The fixture counts it relies on are pinned as follows.
  - 8 new CASES, 3 error + 5 pass → `test_agent_tools_parser[sc1..sc8]`, file total 181 (T1).
  - 21 of 21 real frontmatter lines → `test_no_shell_agents_leave_commands_to_orchestrator` (T5).
  - 6 of 6 survivors killed → T3 rows I3b, I3c, B5, I3e, B1, B2, each with its named failed ids.
- Missing inputs:
  - Unassigned `kind[...]` / `last_open[...]` under S2, S4, S8, S9 → T3 records `crash (KeyError)`, never `assert`. No `.get(` or default is added (Files 1).
  - Empty `stack` under S1 → T3 records `crash (IndexError)`.
  - PyYAML 6.0.1 verdict, and the `hooks:` forms of sc2/sc4 → measured in T2. Not claimed before that. A raise is a D-P stop.
  - CSafeLoader absent under `-I` → T2 writes "not measured (CSafeLoader absent, 6.0.1)".
  - Base count B → T0, measured by I2.
  - A mutant string that no longer matches (after 115) → T3 runner fails "matches 0 times" and never skips the row.
- Compound checks: `_frontmatter_error` structure branch, tests/test_agent_tools.py L366-L381 (conjuncts at L366, L367, L369, L371-L373, L376-L378, L380-L381) → one mutant per conjunct in T3, each with the fixture it fails (assert or crash), or equivalent: S7 (stack keeps the same distinct values in order), S11 (every level is in `dash` or equals `col`), S15 (`op` is False inside the branch). (Applies the line this item adds to the template.)

Recurring issues checked (logs/recurring-issues.md, read first). Open or ESCALATED:
- RI-001 (ESCALATED): no filter or window rule. Every count is computed and pinned (Feasibility above). Nothing is asserted as "always". The one count I1 could not re-derive by hand is the base of 173. T0 measures it, and a different number is a Deviation, not an assumption.
- RI-014 (OPEN): no git or clone-depth path in this item. The T4 `git diff` hunk is a paste only.

Also checked, all GUARDED:
- RI-002: the root cause of this item. Crashes are never counted as `assert`, and no default is added.
- RI-012: each new positive has a negative next to it (sc2 next to sc1, sc4 next to sc3/sc5). Kills are matched on full node ids, never on a substring (Extra research 2).
- RI-015: the env vars and the `True <pyc dir>` line (T3).
- RI-008: T6.
- RI-007: Scope FULL, all through I1-I3.
- RI-010: the log line is left to the orchestrator.
- RI-004/005/006: traces re-done for 4 fixtures and 4 kills. Totals are left to the scripts.

RI-003, RI-009, RI-011 and RI-013 do not apply.

## Expected result
- `pytest tests/test_agent_tools.py` → `181 passed`, with 173 at base. Full suite → B + 8 passed, 1 skipped.
- The PyYAML probe table in 05 matches 03 step 2 on both 6.0.1 (pure) and 6.0.3 (libyaml): sc1, sc3 and sc5 raise; sc2, sc4, sc6, sc7 and sc8 load.
- The kill table in 05 has 24 rows plus the M82-M88 and M73-M75 re-runs.
  - The 6 survivors fail exactly the ids in T3.
  - S7, S11 and S15 are equivalent.
  - Every other row is killed with the outcome type 03 lists.
- templates/build-plan.md gains exactly one line under `## Guardrail tests`.
- The real agent files still pass.
- No parser, docstring or config change.

Log fields: FIT | 2 files planned
