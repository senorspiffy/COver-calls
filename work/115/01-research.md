# 01 Research brief - 115

Type BUG, Scope FULL, opened by A1, 2026-11-27. Branch daily-fixes/2026-11-27 (stacked on daily-fixes/2026-11-26 = PR #40). R1 has no shell: it ran no test, regex, PyYAML call or git command. Repo facts are cited as path:line from reading files. Anything R1 worked out by hand is labelled "R1 trace (not run)". A PyYAML verdict is "measured" only where 111's 04/05/06 or the A1 audit pasted it for that shape. Every other verdict is a prediction for I2 to probe (information only; PyYAML is not a declared dependency, work/104/01-research.md L3).

Recurring issues read first (logs/recurring-issues.md):
- RI-002 (GUARDED) is this item's root cause: a file both PyYAML loaders reject must give a named error, never a tool set. Near miss, not counted (request L14; logs/audit/2026-11-27-111.md L108-L110).
- RI-001: each new rule gets a count on the real tree and on the fixtures (Numbers).
- RI-012: each new check classifies lines by shape, so each needs a negative fixture that looks like the bad shape but loads.
- A1's 111 lesson (logs/audit/2026-11-27-111.md L116-L117, item 114): one mutant per sub-condition of a compound check, not one per rule. Applied below.
- RI-008: no 3.11+ syntax is proposed. RI-015: mutants run with the bytecode guard (I2/I3 duty). RI-010: the orchestrator writes the log line.
- RI-003, 009, 011, 013, 014 do not apply (no calendar, branch, merge-base, realtest or clone path).

Parallel item: 114 edits the same function's fixtures and mutants and is built first (orchestrator). Its five new fixtures are traced against the rules below (F20).

## Question
A1's 111 audit F-3 (logs/audit/2026-11-27-111.md L120-L123) lists five frontmatter shapes for which `agent_tools` returns {Read, Write} while both PyYAML loaders raise:
1. nc1 `- "a"` / `  b` (quoted scalar item, then a deeper line)
2. nc2 `- a # c` / `  b` (comment-ended plain item, then a deeper line)
3. fl1 `- [a]` / `  b` (flow item, then a deeper line)
4. d6b `  a:` / `    b: c` / `  - x` (item at a key's indent after that key's indented value)
5. d6a `a:` / `  b` / `  c: d` (key at the indent of a plain line under an empty-valued key)

For each: which rule gives a named error that matches both loaders, without refusing valid YAML, keeping the 7 real agent files passing, with a fixture and a killing mutant per sub-condition, and the docstring "Known passes" list emptied or justified?

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### Measured verdicts (repo, read only)
F1. All five shapes return {Read, Write} on the 111 build; SafeLoader and CSafeLoader raise on each: nc1 ParserError "expected <block end>, but found '<scalar>'" / CSafe "did not find expected key"; nc2 the same; d6b ParserError "... found '-'" / "did not find expected key"; d6a ScannerError "mapping values are not allowed here" / "... not allowed in this context" (work/111/05-build-report.md L155-L158, L203-L206, PyYAML 6.0.3 libyaml; 6.0.1 pure SafeLoader the same, L180-L183). fl1: both loaders ParserError on 6.0.3, SafeLoader ParserError on 6.0.1 (work/111/06-verification.md L141, L147; logs/audit/2026-11-27-111.md L62).
F2. The exact frontmatter text of those probes is in scratch files that no longer exist (the 111 scratch dir is gone; R1 Grep, 2026-11-27: path does not exist). 03 gives d6a/d6b as written above (work/111/03-handoff.md L149-L150). Whether nc1/nc2/fl1 were wrapped in `hooks:` is UNVERIFIED, so I2 must re-probe each fixture text below, not rely on F1 alone.
F3. Real tree: 7 files under .claude/agents, `---` on L1 and L5 of each; no frontmatter line (L2-L4) starts with a space, tab or `-`, and no `description:` value starts with a quote or bracket (R1 Grep `^(---|[ \t-]|description: ["'\[{])`, 2026-11-27: only L1/L5 markers and body lines L11+ hit). So 0 of 21 real frontmatter lines can be selected by any rule below.

### The code as it stands (tests/test_agent_tools.py, read only)
F4. Continuation test L351-L353: if `prev` is closed and `ind > prev[0]`, the line is a continuation and only `_plain_colon` is checked (VALUE, unless `in_flow`). Nothing records whether the value before it can continue at all.
F5. R-A (111) L380-L383: after a closed non-key, non-block `- ` item, `prev = (dash[-1], False)`. For a key line or a non-item line, `prev = (col, op)`, where `col` is the line's own node column (`_node`, L266-L271).
F6. Quote/flow detection already exists per line: `cut` is set to the closing quote/bracket index when the value starts with `"`, `'`, `[` or `{` (L318-L331; flow only when the line is not `tools:`/`disallowedTools:`); `cut == 0` for a plain value.
F7. `last_open[lv]` is set when a level opens and on landing (L371-L378). It is True after an empty-valued key and stays True when deeper lines then give that key its value. MAP_ITEM (L369-L370) reads it.
F8. R1 trace (not run), nc1 `_fm("hooks:", '- "a"', "  b", TOOLS)`: `- "a"` lands on 0 (map, last_open True), R-A sets prev (0, False); `  b` has ind 2 > 0 → continuation, `_plain_colon("b")` False → no error; TOOLS → ({Read, Write}, None). nc2 and fl1 take the same path (`_node` returns closed, not a key, not a block, L283-L291). This matches F1.
F9. R1 trace (not run), d6b `_fm("hooks:", "  a:", "    b: c", "  - x", TOOLS)`: `  a:` opens level 2 (map, last_open True); `    b: c` opens level 4; `  - x` pops 4, lands on 2: kind map, last_open[2] still True → no MAP_ITEM. Pass. Matches F1.
F10. R1 trace (not run), d6a `_fm("a:", "  b", "  c: d", TOOLS)`: `  b` opens level 2 (kind None), prev (2, False); `  c: d` has ind 2, not > 2 → structure line, lands on 2, kind None → neither SEQ_LEVEL nor MAP_ITEM. Pass. Matches F1.

### YAML / PyYAML reading (primary)
F11. PyYAML `scan_flow_scalar` reads from the opening quote `while self.peek() != quote:` and then steps past the closing quote; the scalar token ends there [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. So a closed quoted value on its line is a complete token; a later line is a new token, not more of the scalar.
F12. PyYAML `scan_plain` stops at a `#` that begins a comment and at a line break whose next line is below the indent threshold [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. The exact break condition `if not spaces or self.peek() == '#' or (not self.flow_level and self.column < indent)` with `indent = self.indent+1` was quoted in work/111/01-research.md F14 and re-read by A1 (logs/audit/2026-11-27-111.md L32-L34).
F13. YAML 1.2.2 §6.6: "Comments must be separated from other tokens by white space characters." and "Comments are a presentation detail and must not be used to convey content information." [https://yaml.org/spec/1.2.2/]. The §7.3 quoted/plain scalar text could not be read (the fetched page ends inside Chapter 6), so the multi-line rules rest on the PyYAML source plus F1's measurements.
F14. `parse_block_mapping_key` raises "while parsing a block mapping" / "expected <block end>, but found %r" and `parse_block_sequence_entry` raises "while parsing a block collection" / "expected <block end>, but found %r" for an unexpected token [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/parser.py]. An indentless sequence continues only while the next token is BLOCK-ENTRY [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/parser.py].
F15. R1 reading of F11/F12/F14 (not run), shapes 1-3: after a closed quoted, flow or ` #`-ended value, the deeper line `b` is a new SCALAR token where the sequence expects BLOCK-ENTRY/BLOCK-END → "expected <block end>, but found '<scalar>'". This is the measured SafeLoader text for nc1/nc2 (F1). The same mechanism applies when the value belongs to a key (`description: "x"` / `  y`): the mapping expects KEY → the same ParserError. Key form predicted, UNVERIFIED.
F16. `save_possible_simple_key` sets `required = not self.flow_level and self.indent == self.column`, and a stale required key raises "could not find expected ':'"; `fetch_value` in block context calls `add_indent(key.column)` [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py].
F17. R1 reading (not run), shape 4 (d6b): when level 4's mapping ends, the scanner is back at indent 2 inside `a`'s parent mapping; `- ` at column 2 adds no indent (equal, F16 add_indent rule in work/111/01-research.md F15), so a BLOCK-ENTRY arrives where KEY is expected → "expected <block end>, but found '-'" (F14). That is the measured text (F1). The indentless-sequence form is valid only as the key's first value (`  a:` / `  - x`, s6 loads, work/111/05-build-report.md L161).
F18. R1 reading (not run), shape 5 (d6a): `a:` is a mapping at indent 0, so the plain value `b` continues on any later line at column ≥ 1 (F12). `  c: d` is a continuation of `b`, and the `: ` inside it raises ScannerError "mapping values are not allowed here", the measured text (F1). So YAML reads the line as a continuation, and the threshold for a bare scalar line is its parent level, not its own column. This is the same mechanism 111's R-A fixed for items (work/111/01-research.md F17).
F19. R1 reading (not run), found while tracing, not in A1's five: `_fm("hooks:", "  a: x", "  b", TOOLS)` (a bare line landing on a map level opened by a scalar-valued key). Trace: `  b` lands on 2, kind map, no dash → no check → pass. PyYAML: `x` ends at the line break (column 2 < threshold 3, F12); `b` saves a required simple key (indent 2 == column 2, F16) with no `:` → predicted ScannerError "could not find expected ':'". UNVERIFIED. It is the indented analogue of 096's NO_KEY (nk1, L604).

### Item 114 interaction (R1 trace, not run)
F20. 114's request fixtures (work/114/request.md L12) under the rules below: `- |` / `  x` / ` b` → block path, unchanged (INDENT(5)); `- - a` / `  b` → structure, lands on seq level 2 → SEQ_LEVEL(4), unchanged; `a:` / `  b` / `  - x` → with Rule P the `  - x` line becomes a continuation with no `: ` → {Read, Write}, which is what 114 expects and is how YAML reads it (A1: loads, logs/audit/2026-11-27-111.md L118); `hooks:` / `-` / `  b: c` and `hooks:` / `- a` / ` b` → unchanged {Read, Write}. No 114 expectation changes. Mutant names must not clash with 114's (see Open question 3).

## Numbers used (show the math)
- File today: 173 tests in tests/test_agent_tools.py (logs/audit/2026-11-27-111.md L46); full suite 1081 passed, 1 skipped (L47). 114 lands first, so I2 takes its base count after 114.
- Real tree: 7 files × 3 frontmatter lines = 21 lines; each rule below selects 0 of 21 (F3).
- Proposed fixtures: 5 request shapes + 3 extra error shapes (kq1, kc1, d6c) + 1 optional (nk17) + 4 negatives (n1-n4) = 12 required, 13 with nk17. Projection 173 + 12 = 185 (186), before 114's additions. Not run.
- Predicted BASE (fixtures added, parser unchanged): the 8 error fixtures fail (nc1, nc2, fl1, d6b, d6a, kq1, kc1, d6c; + nk17 = 9), the 4 negatives pass. R1 trace only.

### Rule N (shapes 1-3): a value that cannot continue
- State: `cont` (bool) next to `prev`, set on every structure line: `cont = not cut and not COMMENT_CUT_RE.search(line[col:])`. `cut` is non-zero exactly for a quoted or flow value (F6); a ` #` after the node column is a comment, because a key cannot hold `[ \t]#` (KEY_RE, L112).
- In the continuation branch (L351-L353), after the existing VALUE check, `if not in_flow and not cont: return NO_CONT.format(n)`. VALUE first keeps g4 (`- "a"` / `  b: c` → VALUE(4), L693) unchanged.
- On a continuation line that holds ` #` (COMMENT_CUT_RE on `t`), set `cont = False`, because the comment ends the plain scalar (F12, F13).
- Text is R3's call, e.g. `NO_CONT = "line indented under a quoted, flow or commented value on frontmatter line {} (item 115)"`.
- `in_flow` skip as 106/111 did (L352): `tools:`/`disallowedTools:` continuations stay with `_field` (c1, c3, j2, y1 keep their 075 texts).
- Fixtures (R1 trace, not run):
  - nc1 `_fm("hooks:", '- "a"', "  b", TOOLS)` → NO_CONT(4). Measured raise (F1).
  - nc2 `_fm("hooks:", "- a # c", "  b", TOOLS)` → NO_CONT(4). Measured raise.
  - fl1 `_fm("hooks:", "- [a]", "  b", TOOLS)` → NO_CONT(4). Measured raise.
  - kq1 `_fm('description: "x"', "  y", TOOLS)` → NO_CONT(3). Predicted raise (F15), UNVERIFIED.
  - kc1 `_fm("description: x", "  more # c", "  again", TOOLS)` → NO_CONT(4). Predicted raise (F12), UNVERIFIED.
  - Negative n4 `_fm("hooks:", "- a#c", "  b", TOOLS)` → {Read, Write}: `#` with no space before it is not a comment (KEY_RE/COMMENT_CUT_RE, L112/L115; nk15 L619). Predicted loads `['a#c b']`, UNVERIFIED. g3 (L692) and v7 (L627) stay as negatives.
- Mutants (one per sub-condition):
  - N1 NO_CONT return → `pass`: nc1, nc2, fl1, kq1, kc1 fail.
  - N2 `cont = not cut` (comment test dropped): nc2 fails.
  - N3 `cont = not COMMENT_CUT_RE.search(...)` (`not cut` dropped): nc1, fl1, kq1 fail.
  - N4 continuation-line comment does not clear `cont`: kc1 fails.
  - N5 NO_CONT check before VALUE: g4 fails (pins the order).
  - N6 comment test on the whole `line` instead of `line[col:]`: predicted no kill (keys cannot hold ` #`); I2 records it as an equivalent mutant if it survives.

### Rule C (shape 4): a key's indented value closes its "open" state
- On a structure line that is not landed (it opens a level deeper than the stack top), set `last_open[stack[-1]] = False` before the new levels are pushed, if the stack is not empty. The stack top is always the node column of the last structure line (L374-L379), so this is the key whose value the new line starts. An item level is never the stack top after an item line (its content column is pushed after it), so `True` set by an item on landing (L373) is not cleared by this.
- MAP_ITEM (L369) then fires. The text "list item at the indent of a key with a value" fits (the key now has a value). R3 may name a new text instead.
- Fixtures (R1 trace, not run):
  - d6b `_fm("hooks:", "  a:", "    b: c", "  - x", TOOLS)` → MAP_ITEM(5). Measured raise (F1).
  - Negative n3 `_fm("hooks:", "  a:", "  - x:", "      y: z", "  - w", TOOLS)`: `      y: z` clears last_open[4] (the `x:` level), not level 2; `  - w` lands on 2 with last_open True (set by the item) → {Read, Write}. Predicted loads `{'hooks': {'a': [{'x': {'y': 'z'}}, 'w']}, ...}`, UNVERIFIED. (The column-0 form would hit 096's NO_KEY first, docstring L47-L48, so it is not used.)
  - Unchanged (R1 trace): s6 (L676), k2 (L696, still MAP_ITEM(6)), d3, k4, nk6, nk7, nk12, v18, v19, v20, p13, q23.
- Mutants:
  - C1 clear removed: d6b fails.
  - C2 clear applied to every open level, not only the top: n3 fails (`  - w` would hit MAP_ITEM).

### Rule P (shape 5): a bare scalar line continues past its parent level
- For a structure line with no dash, no key, not open and not a block header (a bare scalar line), when it is not landed and the stack is not empty, set `prev = (stack[-1], False)` (the parent level before the push) instead of `(col, False)`. A later line with `ind >` the parent is then a continuation and gets the existing VALUE / NO_CONT checks. Basis F18; the same idea as R-A for items. With an empty stack (first line indented), keep `(col, False)`: INDENT already fires later (s5, L675).
- Fixtures (R1 trace, not run):
  - d6a `_fm("a:", "  b", "  c: d", TOOLS)` → VALUE(4). Measured ScannerError (F1), the same error class as g1 (L689).
  - d6c `_fm("hooks:", "  a:", "    b", "    c: d", TOOLS)` → VALUE(5). Predicted ScannerError (F18, threshold 3), UNVERIFIED.
  - Negative n1 `_fm("a:", "  b", "  c", TOOLS)` → {Read, Write}. Predicted loads `{'a': 'b c', ...}`, UNVERIFIED.
  - Negative n2 `_fm("hooks:", "  a:", "    b", "  c: d", TOOLS)` → {Read, Write} (`  c: d` is ind 2, not > 2 → sibling key). Predicted loads, UNVERIFIED.
  - Unchanged: v8 (L628), 114's `a:` / `  b` / `  - x` (F20).
- Mutants:
  - P1 `prev = (col, False)` again: d6a, d6c fail.
  - P2 parent taken as `stack[0]` instead of `stack[-1]`: n2 fails (`  c: d` becomes a continuation → VALUE).

### Optional Rule K (F19, not in the request): bare line on a map level
- A landed structure line with no dash and no key on a level whose kind is `map` → NO_KEY (the 096 text). Fixture nk17 `_fm("hooks:", "  a: x", "  b", TOOLS)` → NO_KEY(4), predicted raise, UNVERIFIED. Mutant K1 (return → `pass`) kills nk17. If R3 cuts it, the docstring must list this shape under "Known passes" (request guardrail) once I2 measures it.

### Docstring
- Replace the 111 "Known passes of files PyYAML rejects ..." and "Not checked ... flow scalar item." sentences (L93-L99) with an "Item 115:" paragraph describing N, C, P (and K if kept), ending "This says nothing about what Claude Code does with such a file." The "Known passes" list is then empty, or holds only shapes I2 measures as still passing with a reason.
- Name the measured versions as measured by I2 (111 measured 6.0.1 and 6.0.3; work/111/05-build-report.md L146, L170).

## Fit for a ~$3k account
Test-only: tests/test_agent_tools.py. It changes no strategy rule, order, premium, dividend, tax or liquidity input, so the $3k limits (100 shares under ~$30, assignment, commissions, spreads) do not apply. It makes the agent-tools drift test give a named error on five more frontmatter shapes both PyYAML loaders reject, so no tool set is read from a file YAML cannot load (RI-002). It makes no claim about which parser Claude Code uses. No real agent file has these lines (F3), so this closes no live hole; it removes documented gaps. Research, not financial advice.

## Open questions
1. Rule K (F19): include it here (same root cause, one fixture, one mutant) or document it as a Known pass and open a follow-up? R1 recommends including it; R3's call.
2. NO_CONT text and whether d6b should reuse MAP_ITEM or get its own text. R1 recommends a new NO_CONT and reusing MAP_ITEM.
3. Mutant names: 114 is built first and may take M89 onward. R1 used N1-N6, C1-C2, P1-P2, K1 to avoid a clash; I1 fixes final names after 114's 05.
4. All predictions (kq1, kc1, d6c, nk17, n1-n4) need I2's two-run probe (pure 6.0.1 under `-I -B -X pycache_prefix`, libyaml 6.0.3 with the env vars; work/111/04-build-plan.md L89-L93). If a predicted raise loads, the fixture stays fail-closed and goes under "Known fail-closed false errors"; if a predicted load raises, it is an RI-002 path and is documented.
5. The five shapes' exact 111 probe text is not in the repo (F2). I2 must probe the fixture text it adds, and 05 must paste it.
6. RI-002: near miss, not counted (request L14). No GUARDED condition changes; the probe for this item is N1/C1/P1 failing their named fixtures once merged.
