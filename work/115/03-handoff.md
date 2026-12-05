# 03 Research hand-off - 115
Status: READY

Type BUG, Scope FULL, so R3 writes no 07-audit-task.md; I1-I3 run. The change is test-only (tests/test_agent_tools.py). Branch daily-fixes/2026-11-27 (stacked on PR #40), read only. Item 114 is built first on the same file (orchestrator). 114 adds 8 CASES (sc1-sc8) and no parser change (work/114/03-handoff.md D1, step 1), so 115's base is 181 tests: 166 CASES + 13 TREE + 2 named (114/03 Self-check 18).

R3 has no shell. It ran no test, mutant, PyYAML call or git command. Every "R3 trace" was done by hand against `_frontmatter_error` as it stands (tests/test_agent_tools.py L294-L388; 114 does not change it), with 114's sc1-sc8 added. I2 confirms each trace by running it.

The only PyYAML verdicts used as facts are measured ones:
- work/111/05-build-report.md L146-L206 (6.0.3 both loaders; 6.0.1 pure SafeLoader) and work/111/06-verification.md L135-L147.
- logs/audit/2026-11-27-111.md L52-L64.
- The orchestrator's facts in R3's task message (2026-11-27 23:3x UTC, PyYAML 6.0.3, SafeLoader and CSafeLoader agree): `hooks:` / `  a: x` / `  b` raises in both loaders and `_frontmatter_error` returns None; `a:` / `  b` / `  - x` loads in both; `hooks:` / `- |` / ` x` loads and the parser gives a false INDENT(4) (114's business).

Every other fixture verdict is a prediction. Step 2 measures it before the parser change, under rule D-P.

Recurring issues checked (logs/recurring-issues.md, read first). Open or ESCALATED: RI-001 (ESCALATED) and RI-014 (OPEN). Also checked, all GUARDED: RI-002, RI-004, RI-005, RI-006, RI-007, RI-008, RI-010, RI-012 and RI-015.
- RI-001: each new rule is a line filter, and the Feasibility column gives its count. Real tree: 21 of 21 frontmatter lines pass and 0 are selected. R3 Grep `^(---|[ \t-]|[A-Za-z]+: ["'\[{|>])` over .claude/agents/*.md, 2026-11-27: the only frontmatter hits are the L1/L5 `---` lines in all 7 files. Existing tests: 0 of 166 CASES change result (Self-check 1, 22). New fixtures: counted per rule. Nothing is asserted as "always".
- RI-014: does not apply. There is no git or clone-depth path.
- RI-002 (root cause, near miss, not counted, request L14): the five request shapes and the orchestrator's sixth now give a named error. Two further holes R3 found are listed by name under "Not checked" (D5), so no known pass goes undocumented. The GUARDED condition does not change. The post-merge probe is N1, C1, P1 and K1 each failing their named fixtures on main.
- RI-004/005: every fixture's expected result, line number and kill list was re-traced against the rule's own code (Self-check).
- RI-006: the totals are left to check_handoff.
- RI-007: Scope FULL. The code change goes through I1-I3.
- RI-008: no 3.11+ syntax (no walrus, no `match`).
- RI-010: the orchestrator writes the log line, and the check_handoff line is left empty.
- RI-012: every new error check has a valid-looking negative fixture pinned by a named mutant: N has nc7 and nc8, C has oc2 and oc3, P has pp4, pp5 and pp6, K has kk2.
- RI-015: mutant and probe runs set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and 05 pastes the env-check line (step 5).
- RI-003, RI-009, RI-011 and RI-013 do not apply: there is no calendar, branch, merge-base or realtest path.

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 1. R1 L3: PyYAML is not a declared dependency | work/104/01-research.md L3; work/114/03-handoff.md row 1 (pyproject.toml L10) | VERIFIED | - |
| 2. R1 L6: RI-002 GUARDED; this is a near miss, not counted | logs/recurring-issues.md L25; request L14 | VERIFIED | - |
| 3. R1 L9: A1's 111 lesson is one mutant per sub-condition | logs/audit/2026-11-27-111.md L116-L117 | VERIFIED | - |
| 4. R1 L13: 114 edits the same function's fixtures and is built first | task message; work/114/03-handoff.md D5 | VERIFIED | - |
| 5. R1 Question: the five shapes of A1 F-3 | logs/audit/2026-11-27-111.md L120-L123; request L9 | VERIFIED | - |
| 6. R1 F1: nc1, nc2, d6b, d6a give {Read, Write}; SafeLoader/CSafeLoader messages as quoted; 6.0.1 pure the same | work/111/05-build-report.md L155-L158, L180-L183, L203-L206 | VERIFIED | - |
| 7. R1 F1: fl1 raises ParserError in both loaders on 6.0.3, SafeLoader on 6.0.1 | work/111/06-verification.md L141, L145-L147; audit L62 | VERIFIED | - |
| 8. R1 F2: the exact 111 probe text is not in the repo; d6a/d6b as written in 111/03 | work/111/03-handoff.md L149-L150; 111/05 L155-L158 shows names only | VERIFIED | - |
| 9. R1 F3: 0 of 21 real frontmatter lines start with a space, tab or `-`, or have a quoted/flow value | R3 Grep (RI-001 line above) | VERIFIED | - |
| 10. R1 F4: continuation test at L351-L353; only `_plain_colon` checked | tests/test_agent_tools.py L351-L353 | VERIFIED | - |
| 11. R1 F5: R-A at L380-L383; otherwise `prev = (col, op)` | tests L380-L383, `_node` L266-L271 | VERIFIED | - |
| 12. R1 F6: `cut` is the closing index for a quote or a non-`tools:` flow value, 0 for plain | tests L310, L318-L331 | VERIFIED | - |
| 13. R1 F7: `last_open` set on open and on landing; True after an empty-valued key; MAP_ITEM reads it | tests L369-L378 | VERIFIED | - |
| 14. R1 F8: nc1 gives ({Read, Write}, None); nc2 and fl1 take the same path | R3 trace (Self-check 3-5, BASE column) | VERIFIED | - |
| 15. R1 F9: d6b passes (`last_open[2]` still True) | R3 trace (Self-check 11) | VERIFIED | - |
| 16. R1 F10: d6a passes (`  c: d` lands on level 2, kind None) | R3 trace (Self-check 14) | VERIFIED | - |
| 17. R1 F11: `scan_flow_scalar` reads `while self.peek() != quote:` | https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py (R3 fetch) | VERIFIED | - |
| 18. R1 F12: `scan_plain` breaks on `not spaces or self.peek() == '#' or (not self.flow_level and self.column < indent)`, `indent = self.indent+1` | work/111/03-handoff.md row 17; audit L32-L34 (L1279, L1307) | VERIFIED | - |
| 19. R1 F13: YAML 1.2.2 §6.6 "Comments must be separated from other tokens by white space characters." / "Comments are a presentation detail and must not be used to convey content information." | https://yaml.org/spec/1.2.2/ (R3 fetch) | VERIFIED | - |
| 20. R1 F14: "while parsing a block mapping" / "while parsing a block collection" with "expected <block end>, but found %r"; an indentless sequence goes on only while BLOCK-ENTRY | https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/parser.py (R3 fetch: `parse_indentless_sequence_entry` emits SequenceEnd on any other token) | VERIFIED | - |
| 21. R1 F15: shapes 1-3 give "expected <block end>, but found '<scalar>'" (a new SCALAR where BLOCK-ENTRY/END is expected) | rows 17, 18, 20; measured text in row 6 | VERIFIED | - |
| 22. R1 F15: the key form (`description: "x"` / `  y`) raises the same ParserError | none (R1: predicted, UNVERIFIED) | UNSUPPORTED | Removed as a fact. nc4 is a fixture whose verdict step 2 measures (D-P) |
| 23. R1 F16: `required = not self.flow_level and self.indent == self.column`; a stale required key raises "could not find expected ':'"; `fetch_value` calls `add_indent(key.column)` | scanner.py (R3 fetch); audit L34 (L559) | VERIFIED | - |
| 24. R1 F17: d6b gives BLOCK-ENTRY where KEY is expected → "… found '-'"; s6 loads | rows 20, 23; 111/05 L158, L161 | VERIFIED | - |
| 25. R1 F18: in d6a, `  c: d` continues `b` and `: ` raises "mapping values are not allowed here" | row 18; measured 111/05 L157 | VERIFIED | - |
| 26. R1 F18: the threshold for a bare scalar line is "its parent level" | row 18 (`indent = self.indent+1`, `self.indent` = the enclosing block collection's column); R3 trace of pp3 | WRONG (part) | Corrected: the threshold is the enclosing collection's column. That is the parent key's column, or the dash column when the parent level is an open `- ` item's content column (R2 FOR 3). Rule P uses `stack[-2]` there (D4) |
| 27. R1 F19: `hooks:` / `  a: x` / `  b` passes the test (`  b` lands on a map level, no check) | R3 trace (Self-check 20); orchestrator: `_frontmatter_error` returns None | VERIFIED | - |
| 28. R1 F19: PyYAML predicted ScannerError "could not find expected ':'", UNVERIFIED | orchestrator fact (task message): raises in both loaders, 6.0.3 | VERIFIED | Fixed with a new source: measured (3-line text, no `tools:` line). R3's copy names no exception class. I2 records the class and re-probes kk1's exact text (step 2) |
| 29. R1 F20: 114's shapes keep their expectations under the new rules | R3 trace of all 8 of 114's fixtures, sc1-sc8 (Self-check 22) | VERIFIED | Note: 114's I3e mutant is no longer killed by sc6 (its `  - x` becomes a continuation under P). It is killed by sc1, sc2, kk2, oc3 and pp3 instead (Self-check 28) |
| 30. R1 Numbers: 173 tests; full suite 1081 passed, 1 skipped | audit L46-L47 | VERIFIED | - |
| 31. R1 Numbers: 21 real lines; each rule selects 0 | row 9; Self-check 2 | VERIFIED | - |
| 32. R1 Numbers: 12 required fixtures, 173 + 12 = 185 | 114/03 Self-check 18 (114 adds 8 → 181) | WRONG | Corrected: base 181 after 114; the map takes 19 fixtures (D1), so 181 + 19 = 200 |
| 33. R1 Numbers: predicted BASE is "the 8 error fixtures fail" | R3 trace | WRONG | Corrected: 11 error fixtures fail (nc1-nc6, oc1, pp1-pp3, kk1) and 8 negatives pass, so `11 failed, 189 passed` (Self-check 23) |
| 34. R1 Rule N: `cont = not cut and not COMMENT_CUT_RE.search(line[col:])`; a key cannot hold `[ \t]#` | tests L112 (KEY_RE `[ \t](?!#)`), L115 | VERIFIED | - |
| 35. R1 Rule N: NO_CONT after the VALUE check keeps g4 at VALUE(4); N5 pins the order | R3 trace (Self-check 24) | VERIFIED | - |
| 36. R1 Rule N: a ` #` on a continuation line clears `cont` | row 18; row 66 | VERIFIED | The clear runs after that line's own checks (step 3 code) |
| 37. R1 Rule N: skip NO_CONT under `in_flow`; c1, c3, j2, y1 keep their 075 texts | R3 trace: those lines have `cont` True, so they keep their texts either way | VERIFIED | Decision D3: no `in_flow` skip (one conjunct fewer; 0 existing cases change) |
| 38. R1: nc1, nc2, fl1 → NO_CONT(4) | R3 trace (Self-check 3-5) | VERIFIED | - |
| 39. R1: kq1 → NO_CONT(3); kc1 → NO_CONT(4) | R3 trace (Self-check 6, 7) | VERIFIED | - |
| 40. R1: n4 `- a#c` / `  b` → {Read, Write} (no space before `#`) | R3 trace (Self-check 9); tests L115 | VERIFIED | - |
| 41. R1 mutants N1-N5 kill lists | R3 trace (Self-check 24) | VERIFIED | N1 also kills the new nc6 |
| 42. R1 N6 (comment test on `line`): predicted no kill | R3 reading: `line[:col]` holds only spaces and dashes; it differs only on an open `- #c` line, whose `prev` is open, so `cont` is never read | VERIFIED | Recorded as equivalent with that reason |
| 43. R1 Rule C: on a line that is not landed, clear `last_open` of the stack top; an item level is never the stack top after an item line | tests L374-L379 (top = max(levels) = col) | VERIFIED | Placed in the `elif stack:` branch after the landing block (step 3) |
| 44. R1: d6b → MAP_ITEM(5) | R3 trace (Self-check 11) | VERIFIED | - |
| 45. R1: n3 → {Read, Write} | R3 trace (Self-check 12) | VERIFIED | - |
| 46. R1: s6, k2, d3, k4, nk6, nk7, nk12, v18-v20, p13, q23 unchanged | R3 trace (Self-check 1) | VERIFIED | - |
| 47. R1: C1 → d6b; C2 → n3 | R3 trace (Self-check 25) | VERIFIED | - |
| 48. R1 Rule P: `prev = (stack[-1], False)` (the parent before the push) | R3 trace of d6d (row 78) | WRONG (part) | Corrected: `stack[-1]` if its kind is not None, otherwise `stack[-2]` (the open item's dash, D4) |
| 49. R1 Rule P applies to a line with "no dash, no key, not open and not a block header" | tests L273-L274, L339-L343 (blank/comment lines never reach `_node`) | WRONG (part) | Corrected: `op` implies a dash or a key, so "not open" adds nothing. R3 also lets P cover a bare block-header line (D4), so its conditions are: not landed, stack not empty, no dash, no key |
| 50. R1: d6a → VALUE(4) | R3 trace (Self-check 14) | VERIFIED | - |
| 51. R1: d6c → VALUE(5) | R3 trace (Self-check 15) | VERIFIED | - |
| 52. R1: n1, n2 → {Read, Write} | R3 trace (Self-check 17, 18) | VERIFIED | - |
| 53. R1: P1 → d6a, d6c; P2 (`stack[0]`) → n2 | R3 trace (Self-check 26) | VERIFIED | P1 also kills pp3 |
| 54. R1 Rule K: a landed line with no dash and no key on a map level → NO_KEY; nk17 → NO_KEY(4); K1 kills it | R3 trace (Self-check 20, 27) | VERIFIED | - |
| 55. R1 docstring plan (replace L93-L99, keep the runtime disclaimer, name the versions I2 measured) | tests L84-L99 | VERIFIED | Text in step 4 |
| 56. R1 Fit: test-only; no strategy rule, order or $3k input | item scope | VERIFIED | - |
| 57. R1 OQ3: N/C/P/K mutant names do not clash with 114's | work/114/03-handoff.md step 3 (I3b, I3c, I3e, B1-B5, S1-S16) | VERIFIED | - |
| 58. R1 OQ4: two-run probe (pure 6.0.1 under `-I -B -X pycache_prefix`, 6.0.3 with the env vars) | work/111/04-build-plan.md L89-L93 | VERIFIED | - |
| 59. R1/R2 PyYAML predictions for unmeasured fixture texts: kq1, kc1, kc2, d6c, d6d, n1-n4, kn1, the K quoted/flow forms, and `['a#c b']` | none (readings of scanner.py/parser.py) | UNSUPPORTED | Removed as facts. Step 2 measures every fixture text, and D-P says what a difference does |
| 60. R2 L3: full language search applies (outside YAML facts go into the docstring) | .claude/agents/r2-improver.md L16 | VERIFIED | - |
| 61. R2: audit F-3 L120-L124 ("No real agent file has any of these lines"); F-1 lesson L116-L117 | audit | VERIFIED | - |
| 62. R2: 111/02 FOR 2 (L19-L22) proposed a no_cont flag; AGAINST 2 (L32-L34) warned; 111 documented instead (tests L93-L99) | work/111/02-improvements.md L19-L22, L32-L34 | VERIFIED | - |
| 63. R2: 111/02 AGAINST 3 (L35-L38) warned that kind/last_open rested on hand traces | work/111/02-improvements.md L35-L38 | VERIFIED | - |
| 64. R2 L10: orchestrator, 23:29 UTC: `hooks:\n  a: x\n  b\n` raises ScannerError in both loaders | R3's task message | VERIFIED | Fixed: R3's copy is timed 23:3x UTC and says "raises in both loaders"; it names no class. 03 cites that copy |
| 65. R2 L12: on 2026-11-27 the only R2 lines so far are N/A (L6-L7) | logs/research/2026-11-27.md L10 | WRONG (part) | Corrected: L10 (23:31, item 118) used German, Korean, Italian before R2-115 (23:35). The rule checks the last cycle (2026-11-26: French, Russian, Turkish, Hindi; L8-L9 there), so the pick stands |
| 66. R2 FOR 1: Tinita, "A comment will end such a plain scalar, so the following example is invalid:" with `multi:` / `  first    # a comment` / `  second   # this is invalid`; "You can only use a comment at the end:" | https://blogs.perl.org/users/tinita/2018/03/strings-in-yaml---to-quote-or-not-to-quote.html (R3 fetch) | VERIFIED | - |
| 67. R2 FOR 1 / Japanese: `  - pymdownx.highlight # コードシンタックス` / `      linenums: true` → "expected <block end>, but found '<block mapping start>'"; "原因 : `:`がないから" | https://qiita.com/ponsuke0531/items/7dd4f81e061722d82af8 (R3 fetch; the fix shown is `- pymdownx.highlight: # …`) | VERIFIED | Translation right ("Cause: because there is no `:`") |
| 68. R2 FOR 1: kc2 passes under Rule N as written (comment lines skip all logic, L343) | R3 trace | VERIFIED | - |
| 69. R2 FOR 1: in kc2, `scan_plain` stops at the `#` after the line break and spaces | row 18; scanner.py `scan_plain_spaces` skips only spaces and breaks (R3 fetch) | VERIFIED | Source reading only; the verdict is in row 59 |
| 70. R2 FOR 1: clear `cont` on a comment line after the block skip; N7 kills kc2; a following non-deeper line is unchanged | R3 trace (Self-check 8, 24) | VERIFIED | Blank lines do not clear it; nc8 and N8 pin that |
| 71. R2 FOR 2: include Rule K (measured, same root cause) | request L12; audit L120-L124; orchestrator fact | VERIFIED | - |
| 72. R2 Spanish: «significa que el parser leyó una clave de mapeo pero llegó al final de la línea o a un token que no eran dos puntos» | https://abacktools.com/es/blog/how-to-detect-and-fix-yaml-errors (R3 fetch; the sentence goes on "antes de encontrar el separador") | VERIFIED | Translation right |
| 73. R2 FOR 2: at the mapping's own indent a line must be a key (`required = …`) | row 23 | VERIFIED | - |
| 74. R2 FOR 2: kn1 `hooks:` / `-` / ` b`: `-` opens level 1 with kind None, ` b` lands there, K must not fire; K2 kills kn1 | R3 trace (Self-check 21, 27) | VERIFIED | - |
| 75. R2 FOR 2: `- a` / ` b` loads (A1) | audit L91-L92, L118 | VERIFIED | - |
| 76. R2 FOR 2: K must be skipped under `in_flow` | R3 scan of CASES: no `tools:`/`disallowedTools:` line lands on a map level without a key or dash | VERIFIED | Decision D3: no skip. 0 existing cases change, and both results fail closed |
| 77. R2 FOR 3: a plain scalar continues while `column >= self.indent + 1`; an indented sequence sets the indent at its dash | row 18; work/111/03-handoff.md row 18 (`fetch_block_entry` / `add_indent`) | VERIFIED | - |
| 78. R2 FOR 3: d6d `hooks:` / `  -` / `    b` / `   c: d` passes under Rule P as written | R3 trace: `  -` pushes {2, 3}; `    b` sets prev (3, False); `   c: d` 3 > 3 false, lands on 3 (kind None) → pass | VERIFIED | - |
| 79. R2 FOR 3: in PyYAML, `   c: d` (column 3) continues `b` and `: ` raises | rows 18, 77 | VERIFIED | Source reading only; the verdict is in row 59 |
| 80. R2 FOR 3: use the open item's dash column; d6d → VALUE(5); P3 kills it | R3 trace (Self-check 16, 26) | VERIFIED | Implemented as `stack[-2]` when `kind[stack[-1]] is None` (D4) |
| 81. R2 FOR 3: real-tree cost 0 | row 9 | VERIFIED | - |
| 82. R2 AGAINST 1: "the eighth patch on `_frontmatter_error` (075, 080, 087, 096, 104, 106, 111, 115; L295 docstring)" | tests L295 names 080, 087, 096, 104, 106, 111 | WRONG (part) | Corrected: 115 is the seventh change to `_frontmatter_error`. 075 built `_field` (L131), so 115 is the eighth counting the whole frontmatter parser |
| 83. R2 AGAINST 1: 16 fixtures; base 173 + 5 = 178; 194 tests | 114/03 D1 (8 fixtures), Self-check 18 | WRONG | Corrected: base 181; the map takes 19 → 200 (Self-check 23) |
| 84. R2 AGAINST 1 mitigation: keep only extras that use a request shape's mechanism; list a cut one under "Known passes" | design review | VERIFIED | Adopted (D1) |
| 85. R2 German: Computerwoche, "a translated Yegulalp article": "unterschiedliche YAML-Verarbeitungsbibliotheken in verschiedenen Programmiersprachen unterschiedliche Ergebnisse liefern" / "Leerzeichen nach einem Zeilenumbruch als YAML-Formatierung und nicht als Teil des Strings interpretiert werden" | https://www.computerwoche.de/article/2815752/so-umgehen-sie-yaml-probleme.html (R3 fetch) | WRONG (part) | Corrected: the page says it is based on an InfoWorld article by Serdar Yegulalp; it is not labelled a translation. Quotes and translations are right |
| 86. R2 Korean: "서로 다른 언어로 이루어지면서 YAML를 처리하는 라이브러리를 이용할 경우, 가끔 결과가 일관적이지 않을 수 있다." / "참고로 줄바꿈 뒤에 오는 공백은 문자열의 일부가 아닌 YAML 서식으로 해석된다." | https://www.itworld.co.kr/article/3574085/yaml%ec%9d%98-%ec%88%a8%ec%9d%80-%ec%98%a4%eb%a5%98%eb%a5%bc-%eb%af%b8%eb%a6%ac-%eb%a7%89%ec%95%84%ec%a3%bc%eb%8a%94-7%ea%b0%80%ec%a7%80-%ed%8c%81.html (R3 fetch; author Serdar Yegulalp) | VERIFIED | Translations right; the same author, so not independent of row 85 |
| 87. R2 AGAINST 2: the docstring should name what was probed, not claim no other pass exists | design review | VERIFIED | Adopted (step 4 text) |
| 88. R2 AGAINST 3: Rule C must run after the pops and before the push, on lines that are not landed | tests L359-L379 | VERIFIED | - |
| 89. R2 AGAINST 3: C3 "clear before the pop loop" may be equivalent on d6b | R3 trace | VERIFIED | R3 defines C3 as "the clear also runs on a landed line". oc3 kills it (Self-check 13, 25), so R2's extra fixture is not needed |
| 90. R2 AGAINST 3: `_node` on `-` then end of line gives col = dash + 1, op True | tests L270-L274; ITEMS_RE L114 | VERIFIED | - |
| 91. R2 AGAINST 3: measured are nc1, nc2, d6b, d6a (6.0.1 pure, 6.0.3 both), fl1 (6.0.3 both, 6.0.1 Safe); the K text on 6.0.3 only | rows 6, 7, 28 | VERIFIED | - |
| 92. R2 Mandarin: "- newline" / "  newline2    # 字符串可以拆成多行，每一行会被转化成一个空格"; "使用 # 开头的内容为注释，注释可以独占一行，也可以写在内容后面。" | https://www.runoob.com/w3cnote/yaml-intro.html (R3 fetch) | VERIFIED | Translations right |
| 93. R2 Portuguese: "Comentários começam com `#` e são ignorados pelos parsers de YAML." / "É fácil colocar um par `key: value` no lugar errado; então, fique de olho na indentação!" | https://www.datacamp.com/pt/blog/what-is-yaml (R3 fetch) | VERIFIED | Translations right |
| 94. R2 Holes 8: two probe runs per fixture; paste the exact fixture text into 05 | work/111/04-build-plan.md L89-L93; 01 F2 | VERIFIED | Step 2 |

**Totals:** 94 rows checked → **81 VERIFIED as-is**, **11 fixed**, **2 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

Rows counted as fixed (11): 26, 28, 32, 33, 48, 49, 64, 65, 82, 83, 85. Rows counted as removed (2): 22, 59. The other 81 rows are VERIFIED as-is. Where one of them has a Fix-cell note, the note adds context or records a decision and changes no claim.

## Removed claims
1. Row 22: the key form `description: "x"` / `  y` raises the same ParserError. Not measured.
2. Row 59: every unmeasured PyYAML verdict on a fixture text (kq1/nc4, kc1/nc5, kc2/nc6, d6c/pp2, d6d/pp3, n1-n4, kn1/kk2, the quoted/flow K forms, `['a#c b']`). Not measured.

None of these may appear in 04/05/06 as a YAML fact. Each may appear only next to a step 2 probe output.

## Decisions
- D1, scope. Take Rules N, C, P and K, with every extra that uses the same mechanism as a request shape (R2 AGAINST 1 mitigation): 19 fixtures, 11 errors and 8 negatives. Cut: R1's s8-style empty-stack fixture (the guard is shared by C and P and crashes every case when dropped, C4); R2's C3 fixture with a pop (oc3 kills C3); the K quoted/flow fixtures (one K fixture plus its negative pin each conjunct).
- D2, error texts. `n` is the test's own count (`i + 2`).
  - New: `NO_CONT = "line indented under a quoted, flow or comment-ended value on frontmatter line {} (item 115)"`.
  - Reused: VALUE (Rule P), MAP_ITEM (Rule C: the key now has a value), NO_KEY (Rule K: the 096 meaning).
- D3: NO_CONT and K are not skipped under `in_flow`. This follows 111 D3. 0 of 166 existing cases change (rows 37, 76; Self-check 1). Inside `tools:` both results fail closed.
- D4, Rule P state.
  - P applies to a structure line that is not landed, with a non-empty stack, no dash and no key. That includes a bare quoted, flow or block-header line (row 49).
  - The parent is `stack[-1]` when `kind[stack[-1]] is not None` (a key's map level), else `stack[-2]`.
  - Reachability: a not-landed line pops nothing, so `stack[-1]` is the node column of the line before, which must be open. That is an open key (kind map) or an open `- ` item. An open item's levels end `[…, dash[-1], col]` with `kind[col]` None, so `stack[-2]` = `dash[-1]`.
  - `prev = (parent, False)` uses `is not None`, because the parent can be 0 (P7 pins it).
- D5, holes R3 found, documented and not fixed (both predicted rejected by YAML, UNVERIFIED; step 2 probes them as information; A1 may open a follow-up):
  - (a) `hooks:` / `-` / ` b` / ` c: d`: a key or bare line at an open item's content column after a plain line there. ` b` lands, so P does not run, and ` c: d` lands on a kind-None level. Making P run on landed lines would break 114's sc1 (INDENT(5) → pass) while block content under `- |` stays misread.
  - (b) `a:` / `  |` / `    t` / `  m`: a no-colon line at a bare block header's column after its content. P makes it a continuation, and the header line has `cont` True. With `  m: x` the result is VALUE(5).
- D-P, the probe rule (as 114 D-P). Step 2 runs before step 3.
  - If any measured verdict differs from the step 2 table, in either interpreter, I2 stops and sends 03 back to R3. The same applies when 6.0.1 and 6.0.3 disagree on a fixture.
  - The probe input, loader and version are never edited to match a prediction.
- D6, the 114 hand-over (114 D5).
  - I1 re-traces Self-check 22 on the post-114 file and re-anchors any 111/114 mutant string that step 3 changes. `prev = (col, op)` moves into an `else:` of a longer chain.
  - If 114's 05 changed the parser after all (for example its block-content rule), I1 re-traces sc1, sc2 and rows 3-21 before the build. Any changed expectation → send back to R3.

## Implementation map
In table cells, `\|` is the Markdown escape for a plain `|` in the file.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | tests/test_agent_tools.py: add `NO_CONT` (D2) after MAP_ITEM, and 19 CASES after 114's sc8 (ids may be renamed if they clash). Rule N: `nc1_quoted_item_then_plain` `_fm("hooks:", '- "a"', "  b", TOOLS)` → NO_CONT(4); `nc2_comment_item_then_plain` `_fm("hooks:", "- a # c", "  b", TOOLS)` → NO_CONT(4); `nc3_flow_item_then_plain` `_fm("hooks:", "- [a]", "  b", TOOLS)` → NO_CONT(4); `nc4_quoted_key_then_plain` `_fm('description: "x"', "  y", TOOLS)` → NO_CONT(3); `nc5_comment_continuation_then_plain` `_fm("description: x", "  more # c", "  again", TOOLS)` → NO_CONT(4); `nc6_comment_line_then_plain` `_fm("description: x", "  # c", "  y", TOOLS)` → NO_CONT(4); `nc7_hash_in_word_item` `_fm("hooks:", "- a#c", "  b", TOOLS)` → {Read, Write}; `nc8_blank_inside_plain` `_fm("description: x", "", "  y", TOOLS)` → {Read, Write}. Rule C: `oc1_item_after_indented_value` `_fm("hooks:", "  a:", "    b: c", "  - x", TOOLS)` → MAP_ITEM(5); `oc2_item_after_nested_item_value` `_fm("hooks:", "  a:", "  - x:", "      y: z", "  - w", TOOLS)` → {Read, Write}; `oc3_item_after_landed_item_value` `_fm("hooks:", "  a:", "  -", "   b", "  - y", TOOLS)` → {Read, Write}. Rule P: `pp1_key_on_plain_level` `_fm("a:", "  b", "  c: d", TOOLS)` → VALUE(4); `pp2_nested_key_on_plain_level` `_fm("hooks:", "  a:", "    b", "    c: d", TOOLS)` → VALUE(5); `pp3_key_on_plain_under_open_item` `_fm("hooks:", "  -", "    b", "   c: d", TOOLS)` → VALUE(5); `pp4_plain_continued` `_fm("a:", "  b", "  c", TOOLS)` → {Read, Write}; `pp5_sibling_key_after_plain` `_fm("hooks:", "  a:", "    b", "  c: d", TOOLS)` → {Read, Write}; `pp6_open_item_then_key` `_fm("hooks:", "  -", "    b: c", TOOLS)` → {Read, Write}. Rule K: `kk1_plain_on_map_level` `_fm("hooks:", "  a: x", "  b", TOOLS)` → NO_KEY(4); `kk2_plain_on_open_item` `_fm("hooks:", "-", " b", TOOLS)` → {Read, Write}. No parser change in this step | – | 1 constant, 19 cases | BASE (post-114 parser + step 1): exactly nc1-nc6, oc1, pp1, pp2, pp3, kk1 fail → `11 failed, 189 passed`. 05 pastes the line and the ids | Fixtures: 11 expect an error (NO_CONT 6, MAP_ITEM 1, VALUE 3, NO_KEY 1; 6 + 1 + 3 + 1 = 11), 8 expect {Read, Write}; 11 + 8 = 19. Real tree: 0 of 21 lines match any fixture shape (row 9) |
| 2 | PyYAML probe before step 3, information only. Two runs as in work/111/04-build-plan.md L89-L93: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso probe.py` (system 6.0.1, pure); (ii) user site with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (6.0.3, libyaml). For each of the 19 fixtures, load the exact frontmatter text (the lines between the `---` lines of the `_fm(...)` string, TOOLS line included) with `yaml.SafeLoader`, and with `yaml.CSafeLoader` if `yaml.__with_libyaml__`. Record `yaml.__version__`, `__with_libyaml__`, and per loader `loads <value>` or `<ExceptionClass> (<problem>)`. Where CSafeLoader is absent, write "not measured (CSafeLoader absent, <version>)". Also probe, as information with no expectation: D5 (a) and (b), `a:` / `  \|` / `    t` / `  m: x`, and `hooks:` / `- \|` / ` x`. Rule D-P applies | scratch dir | probe table in 05 (fixture, test result, expected, measured per loader and version); the exact texts pasted | Expected: raise in both loaders for nc1, nc2, nc3, oc1, pp1 (measured, 111) and kk1 (measured without the TOOLS line, orchestrator); predicted raise for nc4, nc5, nc6, pp2, pp3; predicted load for nc7, nc8, oc2, oc3, pp4, pp5, pp6, kk2. I3 re-runs the probe, and its table must equal 05's | – |
| 3 | `_frontmatter_error`: its docstring becomes "(items 080, 087, 096, 104, 106, 111, 115)". Add `cont = True` before the loop. Replace the code from `ind = len(line) - …` (L350) to the end of the loop body with the block "Step 3 code" below. `_node`, `_field`, the 096 column-0 check, the tab/quote/flow checks and the block skip are unchanged | front lines | first error or None | `pytest tests/test_agent_tools.py` → `200 passed`. The 11 BASE failures pass, and the 181 earlier tests keep their results (Self-check 1, 22) | N: real tree 21 of 21 pass, 0 selected (no indented line, so no continuation line). Fixtures: 0 of 166 existing change; new: nc1-nc6 selected. C: real tree 0 selected (only L2 is not landed, with an empty stack); 0 of 166 change; new: oc1. P: real tree 0 (no indented line); 0 of 166 change (v8 and sc6 keep their pass); new: pp1-pp3. K: real tree 0 (column-0 bare lines are NO_KEY by 096 first); 0 of 166 change; new: kk1. Empty result: no line selected → no error, and `test_no_shell_agents_leave_commands_to_orchestrator` still reports per file |
| 4 | Module docstring. (a) In the "Item 111" paragraph, delete from "Known passes of files PyYAML rejects" to the end of the paragraph ("…after a flow scalar item."), so it ends "…This says nothing about what Claude Code does with such a file." (b) Add the paragraph "Item 115" below (exact text after the code). `<versions>` is what step 2 printed, e.g. "PyYAML 6.0.1 and 6.0.3" | – | text | I1/I3 read the docstring diff against this cell (`ast.get_docstring`, flattened). After step 3, 05 runs `agent_tools` on D5 (a) and (b) and shows {Read, Write} for each (Self-check 30) | – |
| 5 | Mutants, one at a time on a scratch copy, as exact before → after source strings fixed by I1. The runner asserts that each string matches exactly once, restores the file, and runs with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. 05 pastes the env-check line. New rows and expected failing ids (outcome assert unless marked): N1 NO_CONT return → `pass`: nc1-nc6. N2 `cont = not cut`: nc2. N3 `cont = not COMMENT_CUT_RE.search(line[col:])`: nc1, nc3, nc4. N4 continuation-line clear removed: nc5. N5 NO_CONT check moved before the VALUE check: g4. N6 `line[col:]` → `line`: equivalent (row 42). N7 comment-line clear removed: nc6. N8 `elif t:` → `else:`: nc8. C1 clear removed: oc1. C2 clear every stack level: oc2. C3 the clear also runs inside `if landed:`, after the pop, on `stack[-1]` if the stack is not empty: oc3. C4 `elif stack:` → `else:`: crash (IndexError) on the first line of b_no_tools_line and most CASES. P1 the `elif parent is not None:` branch removed: pp1, pp2, pp3. P2 parent `stack[0]`: pp5. P3 parent always `stack[-1]`: pp3. P4 `not dash` dropped: pp6. P5 `not is_key` dropped: s1, s6, oc1 (and more). P6 parent always `stack[-2]`: pp1 crash (IndexError), pp5 assert. P7 `elif parent:`: pp1. K1 NO_KEY return → `pass`: kk1. K2 `kind[ind] == "map"` dropped: kk2, oc3, sc1, sc2. K3 `not is_key` dropped: s6, k4, g3 (and most CASES). K4 `not dash` dropped: s6, nk6, nk7, v19. K5 `landed` dropped: crash (KeyError) on v8, pp1, sc6. Re-run 114's six survivors: I3b → sc1; I3c → sc3, sc5; B5 → sc3, sc5; I3e → sc1, sc2, kk2, oc3, pp3; B1 → sc7, pp6; B2 → sc8. M82-M88, M73-M75 and 114's S1-S16 and B3 keep their 111/06 and 114/05 outcome (killed rows still fail every listed id; S7, S11, S15 stay equivalent); new ids are recorded, not a Deviation | code after step 3 | kill table in 05: failed ids, outcome (assert / crash with the exception / equivalent: reason), full pytest line | Each new row must fail at least its listed ids with the listed outcome. A different list → Deviation with run output. A non-equivalent row with 0 failed → stop, send 03 back to R3. N6 is equivalent if 0 failed; if it fails a test, record the kill and correct the reason | New rows: 24 (N 8, C 4, P 7, K 5; 8 + 4 + 7 + 5 = 24), 23 predicted killed, 1 equivalent (N6) (Self-check 24-27). 114 survivors: 6 of 6 still killed (Self-check 28) |
| 6 | Full suite and real tree | repo | pytest line | `pytest` → B + 19 passed, 1 skipped, where B is I2's own base run after 114. `test_no_shell_agents_leave_commands_to_orchestrator` passes | Real tree: 7 files, 21 lines, all pass (Self-check 2) |

Step 3 code (plain Python 3.10; it replaces L350-L387, the body after the `in_flow` lines; `elif t:` pairs with the existing `if t and not t.startswith("#"):`):
```python
            ind = len(line) - len(line.lstrip(" "))
            if prev and not prev[1] and ind > prev[0]:
                if not in_flow and _plain_colon(t):
                    return VALUE.format(n)
                if not cont:
                    return NO_CONT.format(n)
                if COMMENT_CUT_RE.search(t):
                    cont = False
            else:
                error, col, op, sb = _node(line, n, not line.startswith(FLOW_KEYS))
                if error:
                    return error
                popped = False
                while stack and stack[-1] > ind:
                    stack.pop()
                    popped = True
                if popped and (not stack or stack[-1] != ind):
                    return INDENT.format(n)
                dash = [ind + j for j, ch in enumerate(line[ind:col]) if ch == "-"]
                is_key = bool(KEY_RE.match(line[col:]))
                landed = bool(stack) and stack[-1] == ind
                if landed and not dash and kind[ind] == "seq":
                    return SEQ_LEVEL.format(n)
                if landed and not dash and not is_key and kind[ind] == "map":
                    return NO_KEY.format(n)
                if landed and dash and kind[ind] == "map" and not last_open[ind]:
                    return MAP_ITEM.format(n)
                parent = None
                if landed:
                    stack.pop()
                    last_open[ind] = True if dash else op
                elif stack:
                    last_open[stack[-1]] = False
                    if not dash and not is_key:
                        parent = stack[-1] if kind[stack[-1]] is not None else stack[-2]
                levels = sorted({ind, col} | set(dash))
                for lv in levels:
                    if not (landed and lv == ind):
                        kind[lv] = "seq" if lv in dash else ("map" if lv == col and is_key else None)
                        last_open[lv] = op
                stack.extend(levels)
                if dash and not op and not sb and not is_key:
                    prev = (dash[-1], False)
                elif parent is not None:
                    prev = (parent, False)
                else:
                    prev = (col, op)
                cont = not cut and not COMMENT_CUT_RE.search(line[col:])
                if sb:
                    block = col
            k = KEY_RE.match(line)
            prev_open = line[0] != " " and (_is_item(line) or bool(k and _is_open(line[k.end():])))
        elif t:
            cont = False
```
Every line not named in Rules N/C/P/K is 111's code as it stands. Read `kind` and `last_open` with `[]`, never `.get(…, default)`.

Step 4 "Item 115" paragraph (exact text; wrap to the docstring's width):
"Item 115: a continuation line is an error when the value before it cannot continue in YAML. That is a quoted or flow value, a value cut by a ` #` comment on its own line or on an earlier continuation line, or a plain value followed by a comment-only line (blank lines do not end it). A structure line with no key and no `- ` that opens a deeper level is a value of the level above it. A later line indented past that level, or past the dash of the open `- ` item it sits under, is its continuation. A structure line that opens a deeper level ends the open state of the line it sits under, so a `- ` item at that line's indent must again follow an empty-valued key or another item there. A line with no key and no `- ` that lands on an open level first opened by a key is an error. Item 115's fixtures were checked against <versions> (SafeLoader, and CSafeLoader where present). That does not show that no other file PyYAML rejects passes. This says nothing about what Claude Code does with such a file. Not checked (YAML's reading not checked): a key or plain line at the content column of an open `- ` item after a plain line there (`-` / ` b` / ` c: d`); a line with no `: ` at a bare block header's column after its content (`a:` / `  |` / `    t` / `  m`)."

Prevention guardrail (BUG; the one the request names, made stronger by one mutant per conjunct):
- Each of the five request shapes and the orchestrator's sixth gives a named error: nc1-nc3 NO_CONT, oc1 MAP_ITEM, pp1 VALUE, kk1 NO_KEY.
- Each new check, and each conjunct of it, fails a named fixture under its own mutant (N1-N8, C1-C4, P1-P7, K1-K5). The one equivalent mutant is recorded with its reason.
- RI-012 negatives: nc7, nc8, oc2, oc3, pp4, pp5, pp6, kk2, plus the existing g3, v7, v8, s6 and 114's sc6.
- Every fixture is probed on both PyYAML builds before the change (step 2, D-P).
- The docstring's "Known passes" list is removed. The two remaining known holes are named under "Not checked", and the docstring does not claim completeness.
- The real-tree test still runs over every agent file (step 6).

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| `prev` (step 3) | first meaningful line | `prev = None`: a structure line, never a continuation (unchanged) |
| `cont` before the first structure line | it cannot be read then: a continuation needs `prev`, which only a structure line sets | `cont = True` is set before the loop only to define the name. It is overwritten on every structure line and is never a pass by default |
| `stack[-1]` in the `elif stack:` branch | empty stack (first structure line, or first indented line) | No C clear and no P parent; `prev = (col, op)` as before. A first indented line ends in INDENT later (s5, unchanged) |
| `kind[stack[-1]]` in P | cannot be absent: every stack level is assigned when opened (111 D4) | Read with `[]`. A missing key raises KeyError and the test fails loudly |
| `stack[-2]` when `kind[stack[-1]] is None` | only reachable after an open `- ` line, which pushes `dash[-1]` and `col` (D4) | Never defaulted. If the invariant breaks, IndexError fails the test loudly (P6 shows the crash form) |
| `kind[ind]` in K | K runs only on a landed line, and a landed level is on the stack | `[]`. K5 (`landed` dropped) crashes with KeyError, recorded as "crash" |
| PyYAML verdict for the unmeasured fixture texts | not measured yet | Not claimed (Removed claims 1, 2). Step 2 measures them under D-P |
| CSafeLoader under `-I` | absent (6.0.1 has no libyaml there) | "not measured (CSafeLoader absent, 6.0.1)" |
| Base suite count B | 112-114 share the branch | I2 takes B from its own run. 03 does not state the absolute suite count |
| Claude Code's YAML reader | not named | No runtime claim. The docstring keeps the disclaimer |

## Self-check
R3 traced these by hand (no shell). `n = i + 2`. prev = (column, open). S = stack, K = kind, L = last_open, cont as in step 3. "Lands on c" means S[-1] = c = ind after the pops. The continuation test is prev closed and `ind > prev[0]`. `hooks:` always opens 0 (K map, L True), prev (0, True); it is the first line, so S is empty and the `elif stack:` branch is skipped. TOOLS sets `in_flow`, and unless stated it pops to 0 and lands as a key, so no K, and `_field` gives {Read, Write}.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. Existing 166 CASES unchanged | N fires only on a continuation after cont False; C changes L only on not-landed lines; P changes prev only for not-landed bare lines; K only on landed bare lines on a map level | Continuations after cont False: only g4 (VALUE first, unchanged). Comment lines before a continuation: none (nk12, y3, v19, q23, y6 are followed by structure lines). Not-landed bare lines: v8 (prev (0, False), TOOLS lands → pass), sc6 (`  - x` becomes a continuation, `_plain_colon("- x")` False → pass). Items landing on a map level after a C clear: none (s6, k2, d3, nk6, nk7, nk12, v18, v19, v21, c5, nk9, sc4, sc5, k4 traced; s3, q23, p13 land items only on seq levels). Landed bare lines on map: none. `in_flow` continuations (y1, y4, c1-c3, c5, f1) all have cont True. Errors that come first are unchanged (s1, s2, s4, s5 INDENT; NO_KEY, VALUE, TAB, START, FLOW cases) | 166 of 166 keep their result |
| 2. Real tree | 21 lines, all column-0 keys | L2: S empty → no C/P. L3, L4 land on 0 as keys → no K, no MAP_ITEM. No line is indented → no continuation, so no N | 21 of 21 pass |
| 3. nc1 | N (quote) | `- "a"`: cut = 5; lands on 0 (L True → ok); R-A → prev (0, False); cont = False. `  b`: 2 > 0 → continuation; `_plain_colon("b")` False; cont False; i = 2 | NO_CONT(4) |
| 4. nc2 | N (comment) | `- a # c`: cut 0; `COMMENT_CUT_RE.search("a # c")` hits " #" → cont False; KEY_RE no; R-A prev (0, False). `  b`: 2 > 0, no colon, cont False; i = 2 | NO_CONT(4) |
| 5. nc3 | N (flow) | `- [a]`: `_flow_end` → cut = 5; R-A prev (0, False); cont False. `  b`: 2 > 0; i = 2 | NO_CONT(4) |
| 6. nc4 | N (key, quote) | `description: "x"`: S empty → no C/P; cut > 0 → cont False; prev (0, False). `  y`: 2 > 0, no colon; i = 1 | NO_CONT(3) |
| 7. nc5 | N (continuation comment) | `description: x`: cont True, prev (0, False). `  more # c`: 2 > 0; `_plain_colon` cuts at " #" → "more" → False; cont True → no error; then " #" found → cont False. `  again`: 2 > 0, no colon, cont False; i = 2 | NO_CONT(4) |
| 8. nc6 | N (comment line) | `description: x`: cont True. `  # c`: t = "# c" → `elif t:` → cont False. `  y`: 2 > 0, no colon; i = 2 | NO_CONT(4) |
| 9. nc7 | negative | `- a#c`: no `[ \t]#` → cont True; R-A prev (0, False). `  b`: continuation, cont True → no error. TOOLS: 0 > 0 false; pops 2 → lands 0 | {Read, Write} |
| 10. nc8 | negative | `description: x`: cont True. `""`: t empty → neither branch. `  y`: continuation, cont True. TOOLS lands 0 | {Read, Write} |
| 11. oc1 | C | `  a:`: not landed → L[0] ← False; opens 2 (map, L True); prev (2, True). `    b: c`: structure; not landed → L[2] ← False; key → no P; opens 4; prev (4, False). `  - x`: 2 > 4 false; pops 4; lands on 2; dash; K map; L[2] False; i = 3 | MAP_ITEM(5) |
| 12. oc2 | C negative | `  a:` opens 2 (map, L True). `  - x:`: lands on 2 (L True → ok); L[2] ← True; opens 4 (map, L True); prev (4, True). `      y: z`: not landed → L[4] ← False (not L[2]); opens 6. `  - w`: pops 6, 4; lands on 2; K map, L[2] True → ok. TOOLS pops 4, 2 → 0 | {Read, Write} |
| 13. oc3 | C negative (landed lines) | `  a:` opens 2 (map, L True). `  -`: lands on 2 (L True → ok); L[2] ← True; opens 3 (None, L True); prev (3, True). `   b`: lands on 3; K None → no SEQ_LEVEL/K; landed → no clear; L[3] ← False; prev (3, False). `  - y`: 2 > 3 false; pops 3; lands on 2, K map, L[2] True → ok. TOOLS → 0 | {Read, Write} |
| 14. pp1 | P | `a:` opens 0. `  b`: not landed, S [0]; L[0] ← False; no dash/key → K[0] map → parent 0; opens 2 (None); prev (0, False). `  c: d`: 2 > 0 → continuation; `_plain_colon("c: d")` True; i = 2 | VALUE(4) |
| 15. pp2 | P (nested) | `  a:` opens 2 (map). `    b`: not landed, S [0, 2]; K[2] map → parent 2; prev (2, False). `    c: d`: 4 > 2 → colon; i = 3 | VALUE(5) |
| 16. pp3 | P (open item) | `  -`: not landed; dash → no P; opens 2 (seq), 3 (None); prev (3, True). `    b`: not landed, S [0, 2, 3]; K[3] None → parent S[-2] = 2; prev (2, False). `   c: d`: 3 > 2 → colon; i = 3 | VALUE(5) |
| 17. pp4 | P negative | as pp1 to `  b` (prev (0, False), cont True). `  c`: continuation, no colon, cont True. TOOLS: pops 2 → lands 0 | {Read, Write} |
| 18. pp5 | P negative (sibling) | as pp2 to `    b` (prev (2, False)). `  c: d`: 2 > 2 false → structure; pops 4; lands on 2 (K map, key → no K); L[2] ← False. TOOLS pops 2 → 0 | {Read, Write} |
| 19. pp6 | P negative (open item, key) | `  -` as pp3. `    b: c`: not landed; L[3] ← False; key → no P; prev (4, False). TOOLS pops 4, 3, 2 → 0 | {Read, Write} |
| 20. kk1 | K | `  a: x`: opens 2 (map, L False); prev (2, False). `  b`: 2 > 2 false → structure; lands on 2; no dash; K map ≠ seq; no key; K map → NO_KEY; i = 2 | NO_KEY(4) |
| 21. kk2 | K negative | `-`: lands on 0 (096 prev_open True; L True → ok); opens 1 (None, L True); prev (1, True). ` b`: lands on 1; K None → no SEQ_LEVEL/K; prev (1, False). TOOLS pops 1 → 0 | {Read, Write} |
| 22. 114's sc1-sc8 under 115 | each rule's trigger | sc1: `  x` lands on 2 (K None) → no K, no P (landed); ` b` pops 2, 0 ≠ 1 → INDENT(5). sc2: `  b` lands on 2 (None) → pass. sc3: `  b` lands on 2 (seq) → SEQ_LEVEL(4). sc4: `  - b` lands on seq → pass. sc5: `  a: v` clears L[0]; `name:` lands, L[0] ← True; `- - x` ok; `  b` → SEQ_LEVEL(6). sc6: `  b` P → prev (0, False); `  - x` continuation → pass. sc7: `  b: c` key, not landed → pass. sc8: ` b` continuation → pass | 8 of 8 unchanged |
| 23. Counts | 181 + new; BASE = new error cases on today's parser | 181 + 19 = 200 (CASES 166 + 19 = 185; 185 + 13 + 2 = 200). BASE: nc1-nc6 pass today (no NO_CONT) → 6 fail; oc1 (L[2] True) → 1; pp1, pp2 (land on K None), pp3 (lands on 3) → 3; kk1 → 1; 6 + 1 + 3 + 1 = 11. Negatives pass today (8). 200 − 11 = 189 | BASE `11 failed, 189 passed`; build `200 passed` |
| 24. N mutants | per conjunct | N1: nc1-nc6 pass → 6. N2: nc2 cont True → pass (nc1, nc3, nc4 still cut; nc5, nc6 cleared later). N3: nc1, nc3, nc4 cont True → pass; nc2 still cleared by the comment. N4: nc5 cont stays True → pass. N5: g4 cont False → NO_CONT(4) ≠ VALUE(4). N6: equivalent (row 42). N7: nc6 cont True → pass. N8: nc8 blank clears → NO_CONT(4) | N1 {nc1-nc6}; N2 {nc2}; N3 {nc1, nc3, nc4}; N4 {nc5}; N5 {g4}; N7 {nc6}; N8 {nc8} |
| 25. C mutants | per conjunct | C1: oc1 L[2] True → pass. C2: oc2 `      y: z` clears L[2] too → `  - w` MAP_ITEM(6). C3: oc3 `   b` lands, pop → S[-1] 2 → L[2] ← False → `  - y` MAP_ITEM(6); oc2 `  - x:`/`  - w` clear L[0] only (no item at 0 later); s6, k2, s3, q23, p13 clear levels no item later lands on. C4: S empty on line 1 → `stack[-1]` IndexError | C1 {oc1}; C2 {oc2}; C3 {oc3}; C4 crash |
| 26. P mutants | per conjunct | P1: pp1 `  c: d` lands on 2 (None) → pass; pp2 lands on 4; pp3 lands on 3 → 3 fail. P2: pp5 parent 0 → `  c: d` 2 > 0 → VALUE(5); pp2, pp3 still VALUE. P3: pp3 parent 3 → `   c: d` 3 > 3 false → lands → pass. P4: pp6 `  -` parent 0 → `    b: c` 4 > 0 → VALUE(4); pp3 still VALUE(5). P5: s1 `    a: b` parent 0 → `  c: d` VALUE(4) ≠ INDENT(4); s6 `  a:` → prev (0, False) → `  b: c` VALUE(5); oc1 `    b: c` VALUE(4). P6: pp1 S [0] → S[-2] IndexError; pp5 parent 0 → VALUE(5). P7: pp1 parent 0 is falsy → prev (2, False) → `  c: d` lands → pass | P1 {pp1, pp2, pp3}; P2 {pp5}; P3 {pp3}; P4 {pp6}; P5 {s1, s6, oc1, …}; P6 crash pp1 + pp5; P7 {pp1} |
| 27. K mutants | per conjunct | K1: kk1 → pass. K2: landed bare lines on K None → NO_KEY: kk2 ` b` (4), oc3 `   b` (5), sc1 `  x` (4), sc2 `  x` (4). K3: a landed key on a map level → NO_KEY: s6 `  b: c`, k4 `  c: d`, g3 TOOLS. K4: an item landing on map → NO_KEY: s6 `  - x`, nk6/nk7/v19 `- …`. K5: v8 `  plain text` reads `kind[2]` (absent) → KeyError; pp1, sc6 the same | K1 {kk1}; K2 {kk2, oc3, sc1, sc2}; K3 {s6, k4, g3, …}; K4 {s6, nk6, nk7, v19}; K5 crash |
| 28. 114 survivors after 115 | 114/03 step 3 forms | I3b: sc1 `- \|` → prev (0, False); `  x`, ` b` continuations, cont True → pass. I3c/B5: sc3, sc5 unchanged (no new fixture lands on an inner dash). I3e (K map without a key): sc1, sc2 `  x` lands on 2 (map) → K NO_KEY(4); kk2 → NO_KEY(4); oc3 → NO_KEY(5); pp3 K[3] map → parent 3 → `   c: d` lands → pass; sc6 no longer (continuation). B1: sc7 VALUE(4); pp6 `  -` → prev (2, False) → `    b: c` VALUE(4). B2: sc8 INDENT(4); nc1-nc3 still NO_CONT (2 > 1) | I3b {sc1}; I3c, B5 {sc3, sc5}; I3e {sc1, sc2, kk2, oc3, pp3}; B1 {sc7, pp6}; B2 {sc8}: 6 of 6 killed |
| 29. Thresholds used | `ind > prev[0]` | nc1-nc3 2 > 0 T; nc4 2 > 0 T; nc5 2 > 0 T twice; nc6 2 > 0 T; oc1 2 > 4 F; oc3 `  - y` 2 > 3 F; pp1 2 > 0 T; pp2 4 > 2 T; pp3 3 > 2 T; pp4 2 > 0 T; pp5 2 > 2 F; kk1 2 > 2 F; kk2 ` b` prev open; P3 3 > 3 F; P2 2 > 0 T | as used in rows 3-27 |
| 30. Docstring "Not checked" shapes pass after the build | D5 traces | (a) `-` lands on 0; ` b` lands on 1 (K None), prev (1, False); ` c: d` 1 > 1 F → lands on 1, key, K None → pass. (b) `  \|`: P → prev (0, False), block = 2; `    t` content (4 > 2); `  m`: 2 not > 2 → block ends; 2 > 0 → continuation; header cont True, no colon → pass. `  m: x` → VALUE(5) | both → {Read, Write}, so the docstring is true |

`check_handoff output (run by the orchestrator 2026-11-27 23:56 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 94
totals line: 94 rows -> 81 as-is, 11 fixed, 2 removed
PASS
```
