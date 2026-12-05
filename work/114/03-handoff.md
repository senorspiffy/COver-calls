# 03 Research hand-off - 114
Status: READY

Type BUG, Scope FULL. R3 writes no 07-audit-task.md; I1-I3 run. This item adds test fixtures and one template line. It changes no parser code. Branch daily-fixes/2026-11-27 (stacked on PR #40), read only.

R3 has no shell. It ran no test, mutant, PyYAML call or git command. Every "R3 trace" below was done by hand against tests/test_agent_tools.py as it stands on this branch: `_frontmatter_error` L294-L388, 173 tests (158 CASES + 13 TREE + 2 named; R3 counted the CASES keys L471-L698; A1 ran `173 passed`, logs/audit/2026-11-27-111.md L46). I2 confirms each trace by running it.

The only PyYAML verdicts used as facts are measured ones:
- work/111/06-verification.md L100-L110 (6.0.3, both loaders).
- logs/audit/2026-11-27-111.md L87-L95 (6.0.3 both loaders, and 6.0.1 SafeLoader for B1/B2/B5 shapes).
- The orchestrator's facts in R3's task message (2026-11-27 23:34 UTC, PyYAML 6.0.3, SafeLoader and CSafeLoader agree).

Pure 6.0.1 is not measured for most of the new shapes. I2 measures it in step 2, under rule D-P.

Recurring issues checked (logs/recurring-issues.md, read first). Open or ESCALATED: RI-001 (ESCALATED) and RI-014 (OPEN). Also checked, all GUARDED: RI-002, RI-004, RI-005, RI-006, RI-007, RI-008, RI-010, RI-012 and RI-015.
- RI-001: this item adds no filter or window rule. It adds fixtures only. Their counts are computed in the Feasibility column:
  - Real tree: 21 of 21 frontmatter lines pass and 0 are items or indented (R3 Grep `^(---|[ \t-])` over .claude/agents/*.md, 2026-11-27; row 9).
  - Existing tests: 158 of 158 CASES keep their result, because the parser does not change.
  - Kills: 6 of 6 survivors each fail a named new fixture (Self-check 10-15).
  - Nothing is asserted as "always".
- RI-014: does not apply. There is no git or clone-depth path.
- RI-002 (root cause, near miss, not counted, request L14). I3b, I3c and B5 each turn a named error into a tool set on files both loaders reject. After this item each fails a named fixture: sc1 for I3b, sc3 and sc5 for I3c and B5. S9 is also killed by a wrong result (sc5), not only by a crash. The GUARDED condition does not change. A1's post-merge probe is "I3b, I3c and B5 each fail their named fixture on main".
- RI-012: every new positive has a nearby negative.
  - sc1 (`- |`) has sc2.
  - sc3 and sc5 (`- - `) have sc4.
  - sc6, sc7 and sc8 are the negatives that kill I3e, B1 and B2.
  - The new negatives sit under `hooks:`, because a top-level list gives NO_KEY (orchestrator fact).
- RI-015: every mutant and probe run sets PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and 05 pastes the `True <pyc dir>` line (step 3). This item is one of the "next 3 items" A1 watches.
- RI-004/005: every fixture's expected result and every kill list was traced against the code it pins (Self-check).
- RI-006: totals are left to check_handoff.
- RI-007: Scope FULL. The changes are tests plus one template line, and all of it goes through I1-I3.
- RI-008: no 3.11+ syntax.
- RI-010: the orchestrator writes the log line, and the check_handoff line is left empty.
- RI-003, RI-009, RI-011 and RI-013 do not apply: there is no calendar, branch, merge-base or realtest path.

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 1. R1 L3: PyYAML is not a declared dependency | pyproject.toml L10 `dependencies = ["numpy", "pandas"]` (R3 Grep) | VERIFIED | - |
| 2. R1 L6: RI-002 GUARDED; near miss, not counted; A1 status text at audit L108-L110 | logs/recurring-issues.md L25; request L14; logs/audit/2026-11-27-111.md L108-L110 | VERIFIED | - |
| 3. R1 L7: I3e, B1 and B2 survive only because a negative is missing | request L9; audit L101, L118-L119 | VERIFIED | - |
| 4. R1 L13: the only earlier mentions of 114 are audit 11-26 L117 and 11-27 L20, L27 | R3 Grep of logs/audit/2026-11-2[67].md for "114" (other hits: `--next-id -> 114` L21, and a probe time "114.0 s" L71, neither about this item) | VERIFIED | - |
| 5. R1 Question: six survivors, three in each direction | audit L78-L85, L113-L119; 06 L89-L92 | VERIFIED | - |
| 6. R1 F1: block at L294-L388; state L301-L302; structure block L358-L385 | tests/test_agent_tools.py (R3 read) | VERIFIED | - |
| 7. R1 F2: conjuncts at L366, L367, L369, L371-L373, L376-L378, L380-L381, L383 | tests L366-L383 (R3 read) | VERIFIED | - |
| 8. R1 F3: measured kill lists M82-M88, M73-M75, I3a, I3d, B3, B4; survivors | 06 L77-L92; audit L73-L85 | VERIFIED | - |
| 9. R1 F4: 7 agent files, `---` on L1/L5, 0 of 21 frontmatter lines indented or items | R3 Grep `^(---\|[ \t-])` over .claude/agents/*.md, 2026-11-27: frontmatter hits are only L1/L5 in all 7 files; other hits are L11 or later | VERIFIED | - |
| 10. R1 F5: build gives INDENT(5); I3b gives {Read, Write} | R3 trace (Self-check 2, 10) | VERIFIED | - |
| 11. R1 F5: 6.0.3 ParserError in both loaders; 6.0.1 not measured | 06 L98, L100; audit L87 (6.0.1 run covers B1/B2/B5 only) | VERIFIED | - |
| 12. R1 F5: `min_indent = self.indent+1`, `while self.column == indent` | https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py (R3 fetch; also `indent = max(min_indent, max_indent)`) | VERIFIED | - |
| 13. R1 F6: build gives SEQ_LEVEL(4); I3c gives a tool set | R3 trace (Self-check 4, 11) | VERIFIED | - |
| 14. R1 F6: ScannerError in both loaders on 6.0.3; A1 6.0.1 Safe agrees for this shape | 06 L103; audit L87, L93-L94; orchestrator fact (raises) | VERIFIED | - |
| 15. R1 F7: B5 is killed by the F6 fixture; A1 quote "would kill both I3c and B5" | R3 trace (Self-check 12); audit L94-L95 | VERIFIED | - |
| 16. R1 F8: build gives {Read, Write}; I3e gives MAP_ITEM(4) | R3 trace (Self-check 7, 13) | VERIFIED | - |
| 17. R1 F8: loads on 6.0.3 in both loaders; folds into "b - x" | 06 L107, L116; orchestrator fact | VERIFIED | - |
| 18. R1 F8: `scan_plain` `indent = self.indent+1`, break on `self.column < indent` | scanner.py (R3 fetch) | VERIFIED | - |
| 19. R1 F9: build gives {Read, Write}; B1 gives VALUE(4); both loaders load | R3 trace (Self-check 8, 14); audit L89-L90; orchestrator fact | VERIFIED | - |
| 20. R1 F10: build gives {Read, Write}; B2 gives INDENT(4); loads; g3 does not kill B2 | R3 trace (Self-check 9, 15); audit L91-L92; orchestrator fact | VERIFIED | - |
| 21. R1 F11 S1: IndexError "in every CASE with frontmatter" | R3 trace | WRONG (part) | Corrected. The crash comes on the first line that reaches the structure branch. CASES that return earlier (e.g. q16, q17 START on line 2) do not crash. Kill holds (e.g. b_no_tools_line) |
| 22. S2: KeyError on the first non-item structure line | R3 trace (b_no_tools_line `name: x`: `kind` empty) | VERIFIED | - |
| 23. S3: every landed non-item line gives SEQ_LEVEL (k4, s6, …) | R3 trace (k4 `  c: d`, s6 `  b: c`, y6 `name: x`) | VERIFIED | - |
| 24. S4: KeyError on er1 | R3 trace (`  - x`, `kind[2]` absent) | VERIFIED | - |
| 25. S5: d_yaml_list gives MAP_ITEM | R3 trace (`  - Write` lands on 2, `last_open[2]` False) | VERIFIED | - |
| 26. S6: k2 passes | R3 trace (`last_open[2]` True after `  b: v`) | VERIFIED | - |
| 27. S7: probably equivalent; I2 runs it | R3 reasoning (Self-check 17) | VERIFIED | Reason added: the stack holds the same distinct values in the same order, and every read is `stack[-1]` after popping all values > `ind` |
| 28. S8: crash on nk7, v18, v19 | R3 trace (`- a` landing reads `kind[0]`, never assigned) | VERIFIED | - |
| 29. S9: no existing CASE kills it; the F6 fixture kills it by KeyError | R3 scan of every CASE with a landed item line (d, y2, y7, s3, s6, s7, q23, nk6, nk7, nk12, v18, v19, v21, nk9, c5, g1, g3, g4, k2, d3): none later lands on a level the landed line opened | VERIFIED | Also crashes sc1, sc2 and sc4 (Self-check 16) |
| 30. S10: er1 passes (as M83) | R3 trace | VERIFIED | - |
| 31. S11: equivalent | tests L114 ITEMS_RE, L270-L271, L364 (R3 read) | VERIFIED | - |
| 32. S12: d3 passes | R3 trace | VERIFIED | - |
| 33. S13: s6, nk7 give MAP_ITEM | R3 trace | VERIFIED | - |
| 34. S14: IndexError on v8 | R3 trace (`  plain text`: not op, not sb, not key, `dash` empty) | VERIFIED | - |
| 35. S15: equivalent (`op` False inside the branch) | tests L380 | VERIFIED | - |
| 36. S16: g1, g2, g4 pass (tool set) | R3 trace | VERIFIED | - |
| 37. R1 F12: S9 is the one conjunct that survives today | row 29 | VERIFIED | - |
| 38. R1 F12: fixture gives SEQ_LEVEL(6); S9 and B5 give a tool set | R3 trace (Self-check 6, 12, 16) | VERIFIED | - |
| 39. R1 F12: YAML "predicted to raise, UNVERIFIED" | orchestrator fact: `hooks:`/`  a: v`/`name:`/`- - x`/`  b` raises (6.0.3, both loaders) | VERIFIED | Fixed with the new source: measured on 6.0.3. 6.0.1 not measured (step 2) |
| 40. R1 F13: S11/S15 equivalent by reasoning | tests L114, L364, L374, L380 | VERIFIED | - |
| 41. R1 F13: "An equivalent mutant is a mutant which cannot be killed by any test" (Kushigian et al., ISSTA 2024, §2.2) | https://homes.cs.washington.edu/~rjust/publ/equi_mutants_ems_issta_2024.pdf (R3 fetch) | VERIFIED | - |
| 42. R1 F14: 115 targets the five known-pass shapes; `a:`/`  b`/`  c: d` neighbours F8 | audit L120-L123; work/115/request.md L7-L12 | VERIFIED | - |
| 43. R1 Numbers: 173 = 158 CASES + 13 TREE + 2 named | R3 count of CASES keys; TREE L727-L756; 2 named tests L772, L776; work/111/04-build-plan.md L23 | VERIFIED | - |
| 44. R1 Numbers: 173 + 5 = 178, or 179 with F12 | arithmetic | VERIFIED | The map takes 8 fixtures (R2 FOR 2 added), so the file gets 181 (Self-check 18) |
| 45. R1 Numbers: 1081 passed, 1 skipped at 111's build; I2 takes base B | 06 L57; audit L47 | VERIFIED | - |
| 46. R1 Numbers: 6 of 6 survivors closed with 5 fixtures | Self-check 10-15 | VERIFIED | - |
| 47. R1 expected kill table | Self-check 10-16 | VERIFIED | - |
| 48. R1 Fit: test-only; no strategy rule, order or $3k input | item scope | VERIFIED | - |
| 49. R1 OQ4: 6.0.1 not measured for F5/F8 | audit L87 (B1/B2/B5 only); 06 L98 (6.0.3 only) | VERIFIED | - |
| 50. R1 OQ5: I3's survivor lines list only the shape lines | 06 L100-L110 | VERIFIED | - |
| 51. R1 OQ1: 111's ban on `.get(` is a grep | work/111/04-build-plan.md L140 | VERIFIED | - |
| 52. R2 L3: the orchestrator measured on 6.0.3 with libyaml, both loaders agree, "23:30 UTC" | R3's task message | VERIFIED | Fixed: R3's copy of the orchestrator facts is timed 2026-11-27 23:34 UTC. 03 cites that one |
| 53. R2 L7: no CASE contains `- \|` or `"- - ` | R3 Grep of tests/test_agent_tools.py: 0 matches | VERIFIED | - |
| 54. R2 L8: RI-015 "next 3 items" watch | logs/recurring-issues.md L164 | VERIFIED | - |
| 55. R2 L9: 111/02 AGAINST 1 "seventh patch … for 0 real lines" | work/111/02-improvements.md L29-L31 | VERIFIED | - |
| 56. R2 L10: record `__version__` and `__with_libyaml__` | work/111/02-improvements.md L62 | VERIFIED | - |
| 57. R2 L11: R2 language lines on 11-26/11-27 | logs/research/2026-11-26.md L4, L8, L9; 2026-11-27.md L6, L7 | VERIFIED | - |
| 58. R2 FOR 1: all six of R1's YAML verdicts measured on 6.0.3 | orchestrator facts | VERIFIED | - |
| 59. R2 FOR 1: F12 step trace | R3 trace (Self-check 6) | VERIFIED | - |
| 60. R2 FOR 1: the F6 kill of S9 depends on `kind[...]` staying a subscript | tests L367; work/111/04-build-plan.md L140 | VERIFIED | - |
| 61. R2 FOR 2: N-F5 gives {Read, Write} | R3 trace (Self-check 3) | VERIFIED | - |
| 62. R2 FOR 2: N-F5 predicted to load (UNVERIFIED) | orchestrator fact: top-level `- \|`/`  x`/`  b` loads `['x\nb\n']` | VERIFIED | Fixed with the new source. Measured in the top-level form. The `hooks:` form of the fixture is predicted `{'hooks': ['x\nb\n']}`, and step 2 measures it |
| 63. R2 FOR 2: N-F6 gives {Read, Write}; kills B3 | R3 trace (Self-check 5, 19) | VERIFIED | - |
| 64. R2 FOR 2: N-F6 predicted `[[a, b]]` (UNVERIFIED) | orchestrator fact: top-level `- - a`/`  - b` loads `[['a','b']]` | VERIFIED | Fixed: measured in the top-level form. The `hooks:` form is predicted, and step 2 measures it |
| 65. R2 FOR 2: each new fixture selects 0 real lines | row 9 | VERIFIED | - |
| 66. R2 FOR 3: the g/k/er/nk prefixes are taken; R3 picks the names | tests L604-L698 | VERIFIED | `m` is also taken (`m_disallowed_flow`, L490), so R3 uses `sc1`-`sc8` |
| 67. R2 FOR 3: the kill table needs assert/crash/equivalent outcomes | row 41; request L12 | VERIFIED | Adopted (step 3, step 4) |
| 68. R2 FOR 3: no `>` in L358-L383 lacks a boundary fixture except L359 (pre-111) | tests L358-L383 (R3 read: only L359 `stack[-1] > ind`) | VERIFIED | - |
| 69. R2 AGAINST 1: test content = lines indented past the header's node column | docstring L57-L59; tests L340, L385 | VERIFIED | - |
| 70. R2 AGAINST 1: YAML content may start at dash + 1 (R2 reading) | orchestrator fact: `hooks:`/`- \|`/` x` loads `{'hooks': ['x\n']}` | VERIFIED | Fixed with the new source: measured for the indentless form under `hooks:`. The indented-sequence form is a reading only |
| 71. R2 AGAINST 1: I3b is observable only for lines in (dash, col] | R3 trace: lines > col are block content (L339-L341) in build and mutant; lines ≤ dash are structure lines in both | VERIFIED | - |
| 72. R2 AGAINST 1: `hooks:`/`- \|`/` x` gives INDENT(4), predicted to load (UNVERIFIED) | orchestrator fact: test gives INDENT(4); YAML loads `{'hooks': ['x\n']}` | VERIFIED | Fixed: measured. A fail-closed false error, so it is sent to A1 as a follow-up (Decisions D3). No fix in 114 |
| 73. R2 AGAINST 1: `- \|`/`  a: b: c` is a false VALUE on what YAML reads as block content | none (UNVERIFIED by R2; not measured) | UNSUPPORTED | Removed. R3 trace confirms the test gives VALUE, but the YAML side is unmeasured. Not a fixture, and not a docstring claim |
| 74. R2 AGAINST 1: neither shape is in the docstring's known fail-closed lists | docstring L20-L21, L30-L34, L44-L46, L62-L63, L79-L82 (R3 read) | VERIFIED | - |
| 75. R2 AGAINST 2: crash kills show only that today's data structures crash | reasoning; tests L367, L369 | VERIFIED | Adopted: 05 labels them "crash" (step 3) |
| 76. R2 AGAINST 2: 111 grew from 165 to 173 tests | 06 L36; audit L46 | VERIFIED | - |
| 77. R2 AGAINST 3: 115 may rewrite L380-L381; record mutants as source strings | work/115/request.md L11-L12 | VERIFIED | Adopted (step 3 strings) |
| 78. R2 AGAINST 3: a naive 115 rule would make F8 a false error | R3 trace: `  - x` is not a key line | VERIFIED | - |
| 79. R2 AGAINST 3: 6.0.1 measured only for B1/B2/B5 shapes; loaders disagree on tabs | audit L87; docstring L71-L73 | VERIFIED | - |
| 80. R2: Languages N/A (no new external claim, no docstring sentence) | .claude/agents/r2-improver.md L16 | VERIFIED | Holds: R3 adds no docstring sentence (Decisions D2) |
| 81. R2 Holes 9: B + 5 / B + 6 / B + 8 | arithmetic | VERIFIED | The map uses B + 8 |
| 82. R2 Holes 1: the test starts `- \|` content at dash + 3 | `block = col` = dash + 2; content needs indent > block (L340) | VERIFIED | - |

**Totals:** 82 rows checked → **74 VERIFIED as-is**, **7 fixed**, **1 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

Rows counted as fixed (7): 21, 39, 52, 62, 64, 70, 72. Row counted as removed (1): 73. The other 74 rows are VERIFIED as-is. Where one of them has a Fix-cell note, the note adds context or records a choice and changes no claim.

## Removed claims
1. Row 73: `hooks:` / `- |` / `  a: b: c` is a fail-closed false VALUE error. The test result (VALUE(4)) is an R3 trace, but no PyYAML verdict exists for it. It may appear in 05/06 only next to a probe output, as information.

## Decisions
- D1 (R1 OQ1, R2 FOR 1/2): take all eight fixtures: R1's five, F12 and R2's two negatives. Cost: 8 CASES on 0 real lines. Without F12, S9 is killed only by a crash. Without sc2/sc4, the new `- |` and `- - ` positives have no valid-YAML neighbour (RI-012). Names use the free prefix `sc`.
- D2 (R1 OQ6): no docstring change. The fixtures add no rule, so the module docstring stays true as written. R2's language N/A therefore holds (row 80).
- D3 (R2 AGAINST 1): the measured false INDENT(4) on `hooks:` / `- |` / ` x` (YAML loads `{'hooks': ['x\n']}`) is fail-closed and touches 0 real lines. 114 does not fix it, does not pin it and does not document it. A1 gets a follow-up candidate: list it under "Known fail-closed false errors" in the 111 paragraph, or move block content to dash + 1. If content moves to dash + 1, `not sb` becomes equivalent and sc1 then guards against a content rule that swallows ` b` (row 71). 115 rewrites the same docstring next, so the line belongs there or in its own item.
- D4 (R1 OQ3, request L12): this item's guardrail is the kill table (step 3). Every sub-condition gets one row with an outcome: `assert` (a named fixture fails on its expectation), `crash` (a named fixture raises IndexError/KeyError) or `equivalent: <reason>`. The process guardrail is one line in templates/build-plan.md (step 4), so the next plan with a compound check lists a mutant per conjunct. That change needs the person's OK in PR review.
- D-P, the probe rule. Step 2 runs before step 1's ids are final.
  - If any measured verdict differs from the step 2 table, in either interpreter, I2 stops and sends 03 back to R3.
  - The probe input, loader and version are never edited to match a prediction.
  - If 6.0.1 and 6.0.3 disagree on a shape, that is a difference too.
- D5 (115 hand-over): 115's I1 must keep sc1-sc8 green and re-run I3b, I3c, B5, I3e, B1 and B2 from step 3's source strings. If 115 rewrites a target line, it re-anchors the string and does not drop the row.

## Implementation map
In table cells, `\|` is the Markdown escape for a plain `|` in the file.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | tests/test_agent_tools.py: add 8 CASES after `k4_reopened_level_map`. No parser, constant or docstring change. `sc1_block_item_dedent`: `_fm("hooks:", "- \|", "  x", " b", TOOLS)` → None, `INDENT.format(5)`. `sc2_block_item_content_col`: `_fm("hooks:", "- \|", "  x", "  b", TOOLS)` → {Read, Write}. `sc3_nested_item_then_plain`: `_fm("hooks:", "- - a", "  b", TOOLS)` → None, `SEQ_LEVEL.format(4)`. `sc4_nested_item_then_item`: `_fm("hooks:", "- - a", "  - b", TOOLS)` → {Read, Write}. `sc5_stale_kind_relanded`: `_fm("hooks:", "  a: v", "name:", "- - x", "  b", TOOLS)` → None, `SEQ_LEVEL.format(6)`. `sc6_plain_under_key_then_dash`: `_fm("a:", "  b", "  - x", TOOLS)` → {Read, Write}. `sc7_empty_item_then_key`: `_fm("hooks:", "-", "  b: c", TOOLS)` → {Read, Write}. `sc8_item_then_one_col`: `_fm("hooks:", "- a", " b", TOOLS)` → {Read, Write} | – | 8 CASES | `pytest tests/test_agent_tools.py` → `181 passed`. All 8 pass on today's parser (Self-check 2-9, 18) | Real tree: 21 of 21 frontmatter lines pass, 0 match any new shape (R3 Grep, row 9). Existing: 158 of 158 CASES unchanged (no parser change). New: 3 expect an error (INDENT 1, SEQ_LEVEL 2), 5 expect {Read, Write}; 3 + 5 = 8 |
| 2 | PyYAML probe, information only (PyYAML is not a dependency). Two runs, as in work/111/04-build-plan.md L89-L92: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso probe.py` (system 6.0.1, pure); (ii) user site with the RI-015 env vars (6.0.3, libyaml). For each of sc1-sc8 load the exact frontmatter text (the lines between the `---` lines of the `_fm(...)` string, TOOLS line included) with `yaml.SafeLoader`, and with `yaml.CSafeLoader` if `yaml.__with_libyaml__`. Record `yaml.__version__`, `__with_libyaml__` and, per loader, `loads <value>` or `<ExceptionClass> (<problem>)`. Where CSafeLoader is absent, write "not measured (CSafeLoader absent, <version>)". Also probe `hooks:` / `- \|` / ` x` / TOOLS as information (D3). Rule D-P applies | scratch dir | probe table in 05 (fixture, test result, expected, measured per loader and version) | Expected (6.0.3 measured, 6.0.1 predicted): sc1 raises (ParserError, 06 L100); sc2 loads (predicted `{'hooks': ['x\nb\n'], 'tools': 'Read, Write'}`); sc3 raises (ScannerError, 06 L103); sc4 loads (predicted, inner list `['a', 'b']`); sc5 raises (orchestrator); sc6, sc7, sc8 load (06 L107, audit L89-L92, orchestrator); info ` x` loads, test INDENT(4). I3 re-runs the probe, and its table must equal 05's | – |
| 3 | Kill table, on a scratch copy only. Mutant runs set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and 05 pastes the env-check line. Each mutant is an exact before → after source string. The runner asserts it matches exactly once, restores the file, and runs `pytest -q -p no:cacheprovider tests/test_agent_tools.py`. Strings and expected failures are in the "Step 3 mutants" table below. 05 records per row: failed ids, outcome (`assert` / `crash` with the exception / `equivalent: <reason>` / `survives`), and the full pytest line | code after step 1 | 05 kill table | (a) Survivors: I3b, I3c, B5, I3e, B1 and B2 fail exactly their listed ids. A different list → Deviation with run output. (b) S1-S16, B3: every listed id is in the failed set, and the outcome type matches. Extra ids are recorded, not a Deviation. (c) S7, S11, S15 are `equivalent` if 0 failed. If one fails a test, record the kill and correct the reason. (d) A non-equivalent row with 0 failed → stop, send 03 back to R3. (e) M82-M88 and M73-M75 still fail every id of their 111/06 list. The new ids predicted in Self-check 20 are recorded, not a Deviation | Survivors: 6 of 6 rows predicted killed (Self-check 10-15). S rows: 13 of 16 killed, 3 equivalent (Self-check 16-17) |
| 4 | templates/build-plan.md: under `## Guardrail tests`, after the `Missing inputs:` bullet, add `- Compound checks: <check, file:line> → one mutant per conjunct, each with the fixture it fails (assert or crash), or equivalent: <reason> (item 114)`. No other template line changes. Needs the person's OK in PR review | – | 1 line | `test_rules_branch_template_line[templates/build-plan.md]` still passes (it counts only the RULES BRANCH line). 05 pastes the `git diff` hunk (one added line) | – |
| 5 | Full suite and real tree | repo | pytest line | `pytest` → B + 8 passed, 1 skipped. B is I2's own base run (112/113 share the branch). `test_no_shell_agents_leave_commands_to_orchestrator` passes | Real tree: 7 files, 21 lines, all pass (row 9) |

Step 3 mutants (exact strings; indentation as in the file; each string must match exactly once):

| Id | Before | After | Expected failing ids | Outcome |
|---|---|---|---|---|
| I3b | `if dash and not op and not sb and not is_key:` | `if dash and not op and not is_key:` | sc1 | assert |
| I3c | `prev = (dash[-1], False)` | `prev = (dash[0], False)` | sc3, sc5 | assert |
| B5 | `kind[lv] = "seq" if lv in dash else` | `kind[lv] = "seq" if lv in dash and lv == ind else` | sc3, sc5 | assert |
| I3e | `("map" if lv == col and is_key else None)` | `("map" if lv == col else None)` | sc6 | assert |
| B1 | `if dash and not op and not sb and not is_key:` | `if dash and not sb and not is_key:` | sc7 | assert |
| B2 | `prev = (dash[-1], False)` | `prev = (dash[-1] + 1, False)` | sc8 | assert |
| B3 | `if landed and not dash and kind[ind] == "seq":` | `if landed and kind[ind] == "seq":` | d_yaml_list, q23, s3, s7, y2, y7, sc4 | assert |
| S1 | `landed = bool(stack) and stack[-1] == ind` | `landed = stack[-1] == ind` | b_no_tools_line (and most CASES) | crash (IndexError) |
| S2 | `if landed and not dash and kind[ind] == "seq":` | `if not dash and kind[ind] == "seq":` | b_no_tools_line (and most CASES) | crash (KeyError) |
| S3 | `if landed and not dash and kind[ind] == "seq":` | `if landed and not dash:` | k4, s6, y6 (and most CASES) | assert |
| S4 | `if landed and dash and kind[ind] == "map" and not last_open[ind]:` | `if dash and kind[ind] == "map" and not last_open[ind]:` | er1_key_at_item_dash | crash (KeyError) |
| S5 | `if landed and dash and kind[ind] == "map" and not last_open[ind]:` | `if landed and dash and not last_open[ind]:` | d_yaml_list | assert |
| S6 | `last_open[ind] = True if dash else op` | `last_open[ind] = True` | k2_item_after_reset_key | assert |
| S7 | the two lines `stack.pop()` / `last_open[ind] = True if dash else op` inside `if landed:` | the second line only | none expected | equivalent: the stack keeps the same distinct values in the same order; every read is `stack[-1]` after popping all values > `ind` |
| S8 | `if not (landed and lv == ind):` | `if lv != ind:` | nk7, v18, v19 | crash (KeyError) |
| S9 | `if not (landed and lv == ind):` | `if not landed:` | sc1, sc2, sc3, sc4 (crash); sc5 (assert) | crash + assert |
| S10 | `kind[lv] = "seq" if lv in dash else ("map" if lv == col and is_key else None)` | `kind[lv] = "map" if lv == col and is_key else None` | er1, sc3, sc5 | assert |
| S11 | `("map" if lv == col and is_key else None)` | `("map" if is_key else None)` | none | equivalent: every level is in `dash` or equals `col` (L114, L270-L271, L364) |
| S12 | `last_open[lv] = op` | `last_open[lv] = True` | d3_item_after_scalar_key | assert |
| S13 | `last_open[lv] = op` | `last_open[lv] = False` | s6, nk7 | assert |
| S14 | `if dash and not op and not sb and not is_key:` | `if not op and not sb and not is_key:` | v8_open_parent_plain | crash (IndexError) |
| S15 | `prev = (dash[-1], False)` | `prev = (dash[-1], op)` | none | equivalent: `op` is False inside the branch (L380) |
| S16 | `prev = (dash[-1], False)` | `prev = (dash[-1], True)` | g1, g2, g4 | assert |

Prevention guardrail (BUG, the one A1 proposed, request L12):
- Each survivor fails a named fixture: I3b → sc1; I3c and B5 → sc3 and sc5; I3e → sc6; B1 → sc7; B2 → sc8.
- Each conjunct of 111's compound checks has a row with a named fixture, or a reason it is equivalent (step 3).
- Each fixture is probed on both PyYAML builds before its expectation is final (step 2, D-P).
- RI-012 negatives sit next to each new positive (sc2, sc4).
- The build-plan template asks for a mutant per conjunct from now on (step 4).
- The real-tree test still runs (step 5).

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| `kind[ind]` / `last_open[ind]` under a mutant that skips an assignment (S2, S4, S8, S9) | the key is missing | KeyError. 05 writes "crash (KeyError)". It is never counted as "assert", and no fixture or mutant may use `.get(` or a default to make it run on |
| `stack[-1]` on an empty stack (S1) | first structure line | IndexError, recorded as "crash (IndexError)" |
| PyYAML 6.0.1 verdict for sc1-sc8 | not measured yet | Not claimed. Step 2 measures it, under rule D-P |
| PyYAML verdict for the `hooks:` forms of sc2 and sc4 | only the top-level forms are measured | Not claimed. Step 2 measures them. A raise is a D-P stop |
| CSafeLoader under `-I` | absent (6.0.1 has no libyaml there) | "not measured (CSafeLoader absent, 6.0.1)" |
| Base suite count B | 112/113 share the branch | I2 takes B from its own run. 03 does not state the absolute count |
| Line numbers after 115 | 115 may rewrite L380-L381 | Mutants are source strings (step 3). If a string no longer matches, the runner fails ("matches 0 times") and does not skip the row |
| YAML reading of `- \|` / `  a: b: c` | not measured | Removed (row 73). Not used |
| Claude Code's YAML reader | not named | No runtime claim. The docstring is unchanged |

## Self-check
R3 traced these by hand (no shell). `n = i + 2`. prev = (column, open). S = stack, K = kind, L = last_open. "Lands on c" means S[-1] = c = ind after the pops. The continuation test is `prev` closed and `ind > prev[0]` (L351). `hooks:` always opens 0 with K map, L True, prev (0, True). TOOLS (`tools: Read, Write`) sets `in_flow`. Unless stated, TOOLS pops to 0, lands on a K map level as a non-item, and `_field` gives {Read, Write}.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. Real tree | 21 lines, column 0, no item | 0 dash, 0 indent → no new path is reached | 21 of 21 pass |
| 2. sc1 | INDENT after a block item | `- \|`: col 2, dash [0], sb True, lands on 0 (K map, L True → no MAP_ITEM). Opens 2 (K None, L False); S [0, 2]; not-sb → prev (2, False); block = 2. `  x`: 2 > 2 false → block ends; structure; lands on 2 (K None). ` b`: 1 > 2 false; pops 2 → S [0]; 0 ≠ 1; i = 3 | INDENT(5) |
| 3. sc2 | negative | as sc1 to `  x`. `  b`: 2 > 2 false, lands on 2 (K None) → ok. TOOLS lands on 0 | {Read, Write} |
| 4. sc3 | SEQ_LEVEL on an inner dash | `- - a`: col 4, dash [0, 2]; lands on 0 (K map, L True). Opens 2 (seq), 4 (None); prev (2, False). `  b`: 2 > 2 false; pops 4, lands on 2; no dash, K seq; i = 2 | SEQ_LEVEL(4) |
| 5. sc4 | negative | as sc3. `  - b`: pops 4, lands on 2 with dash [2]; K seq ≠ map → no MAP_ITEM; opens 4. TOOLS lands on 0 | {Read, Write} |
| 6. sc5 | stale kind reassigned | `  a: v`: not landed (S[-1] 0); opens 2 (K map, L False); prev (2, False). `name:`: 0 > 2 false; pops 2; lands on 0; L[0] ← True. `- - x`: lands on 0 (map, L True); K[2] ← seq, K[4] ← None. `  b`: pops 4, lands on 2, K seq; i = 4 | SEQ_LEVEL(6) |
| 7. sc6 | negative | `a:` opens 0 (map, L True). `  b`: opens 2 (K None, not a key); prev (2, False). `  - x`: 2 > 2 false; lands on 2 with dash; K None ≠ map. TOOLS pops 4, 2 → 0 | {Read, Write} |
| 8. sc7 | negative | `-`: ITEMS_RE matches via `$`, col 1, op True, dash [0]; lands on 0. Opens 1 (None, L True); `not op` false → prev (1, True). `  b: c`: prev open → structure; not landed (S[-1] 1); opens 2. TOOLS pops 2, 1 → 0 | {Read, Write} |
| 9. sc8 | negative, boundary | `- a`: prev (dash[-1] = 0, False). ` b`: 1 > 0 → continuation; `_plain_colon("b")` False. TOOLS: 0 > 0 false; pops 2 → 0 | {Read, Write} |
| 10. I3b | prev = (0, False) after `- \|` | sc1: `  x` 2 > 0 → continuation; ` b` 1 > 0 → continuation; TOOLS lands on 0 → tool set ≠ INDENT(5). sc2: both lines are continuations → the same {Read, Write}. No other new case has sb | fails sc1 only |
| 11. I3c | prev = (dash[0], False) | sc3: (0, False); `  b` 2 > 0 → continuation → tool set. sc5: the same at line 6. sc4: `  - b` 2 > 0 → continuation, no `: ` → same. sc8: dash [0], so dash[0] = dash[-1] | fails sc3, sc5 |
| 12. B5 | K[2] for the inner dash = None | sc3: `  b` lands on 2, K None → no error → tool set. sc5: K[2] None (stale map overwritten) → tool set. sc4: `  - b` K None ≠ map → same | fails sc3, sc5 |
| 13. I3e | node column K = map without a key | sc6: K[2] map, L[2] False → `  - x` MAP_ITEM(4). sc2: K[2] map, but only non-items land → same. sc4: K[4] map, nothing lands on 4. sc7: K[1] map, nothing lands on 1. sc8: K[2] map, ` b` is a continuation | fails sc6 only |
| 14. B1 | `not op` dropped | sc7: prev (0, False); `  b: c` 2 > 0 → continuation; `_plain_colon("b: c")` True → VALUE(4). No other new case has an open item | fails sc7 only |
| 15. B2 | prev = (dash[-1] + 1, False) | sc8: prev (1, False); ` b` 1 > 1 false → structure; pops 2; 0 ≠ 1 → INDENT(4). sc3/sc5: prev (3, False); `  b` 2 > 3 false → same SEQ_LEVEL. sc4 the same. sc6: TOOLS unchanged. g3: `  b` 2 > 1 → still a continuation | fails sc8 only |
| 16. S9 | landed line assigns no new level | sc1/sc2: `- \|` lands → K[2] missing; `  x` lands on 2 → `kind[2]` KeyError. sc3: `  b` → KeyError. sc4: `  - b` → R-C reads `kind[2]` → KeyError. sc5: K[2] stays map (stale) → `  b` no SEQ_LEVEL; TOOLS → tool set. sc6-sc8: no later line lands on an unassigned level | crash sc1-sc4; assert sc5 |
| 17. S7 equivalent | duplicate `ind` on S | In the build, the landed `ind` is popped, then pushed again as min(levels). In the mutant it stays, so S has `ind` twice. The pop loop removes all values > `ind`; `popped`, `landed` and INDENT depend only on that and on S[-1]. The distinct values and their order are the same | no observable change (I2 confirms) |
| 18. Counts | 173 + new | CASES 158 + 8 = 166. File 166 + 13 + 2 = 181. Suite B + 8. Split: errors 3 (sc1, sc3, sc5), passes 5 (sc2, sc4, sc6, sc7, sc8); 3 + 5 = 8 | `181 passed` |
| 19. B3 | `not dash` dropped in R-B | sc4: `  - b` lands on 2 (seq) → SEQ_LEVEL(4). sc3/sc5 already SEQ_LEVEL. sc6: lands on K None | adds sc4 to the 6 measured ids |
| 20. Existing mutants on the new cases (recorded, not a Deviation) | 111/06 forms | M82 (prev = (col, op)): sc8 prev (2, False) → ` b` structure → INDENT(4) → adds sc8. M83 (no SEQ_LEVEL return): adds sc3, sc5. M84: no new (no MAP_ITEM case). M85, M86: no new (traced sc3-sc8). M87 (`setdefault`): sc5 K[2] stays map → tool set → adds sc5. M88 (a landed level takes the line's kind): a column-0 item makes K[0] seq, and TOOLS lands on it → SEQ_LEVEL(5) in sc4, sc7, sc8 and SEQ_LEVEL(6) in sc2 → adds sc2, sc4, sc7, sc8 (sc1 is still INDENT first; sc3, sc5 are still SEQ_LEVEL on 2). M73-M75: forms not in 03, so I2 records the result | M82 +sc8; M83 +sc3, sc5; M87 +sc5; M88 +sc2, sc4, sc7, sc8 |
| 21. Distinct survivor kills | rows 10-15 | I3b {sc1}; I3c {sc3, sc5}; B5 {sc3, sc5}; I3e {sc6}; B1 {sc7}; B2 {sc8}. I3c and B5 share a list but are both killed. S9 adds sc5 by a wrong result | 6 of 6 killed |
| 22. Thresholds used | `ind > prev[0]` | sc1 `  x` 2 > 2 F, ` b` 1 > 2 F; sc3 2 > 2 F; sc5 2 > 2 F; sc6 2 > 2 F; sc7 prev open; sc8 1 > 0 T; B2 1 > 1 F; I3b 2 > 0 T, 1 > 0 T; I3c 2 > 0 T; B1 2 > 0 T; g3 under B2 2 > 1 T | as used in rows 2-15 |

`check_handoff output (run by the orchestrator 2026-11-27 23:42 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 2
fact-check rows: 82
totals line: 82 rows -> 74 as-is, 7 fixed, 1 removed
PASS
```
