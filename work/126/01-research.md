# 01 Research brief - 126

Type BUG, Scope FULL, opened by A1, 2026-11-29. Branch daily-fixes/2026-11-29. R1 has no shell, so it ran no test, no PyYAML call and no regex. Repo facts are cited as path:line from reading the files. "R1 trace (not run)" means R1 worked the result out by hand from the code. "R1 reading (not run)" means R1 predicted a loader result from the PyYAML/libyaml source or the YAML spec. Every test result and loader result in the probe table is UNVERIFIED until I2 measures it on PyYAML 6.0.1 (SafeLoader) and 6.0.3 (SafeLoader and CSafeLoader), as the request asks (work/126/request.md L7).

Recurring issues read first (logs/recurring-issues.md):
- RI-002 (GUARDED, 10 occurrences) is the class. 126 is listed as a near miss, not counted (L25; request L14). The (c) and (d) predictions below are fail-open shapes: the test returns {Read, Write} for a file PyYAML rejects. That is the RI-002 direction. If they are measured, they are pinned as `kp`, not fixed, unless R2/R3 choose a fix.
- RI-001: every count below is a count of named probe texts, not a claim about every file.
- RI-012: if a rule is added (an optional fix), it needs a negative fixture that looks like the bad shape but loads (for example `description: a@b` next to `description: @x`).
- RI-015: probe and mutant runs set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX, and paste the env line (I2/I3 duty).
- RI-016 (OPEN): if mutants are run, add a BASE row. RI-006: the orchestrator's scripts make the counts. RI-010: the orchestrator writes the log line.
- RI-003, 007, 009, 011, 013, 014 do not apply: this item touches no calendar, scope, branch, merge-base, realtest or clone path.

## Question
The module docstring of tests/test_agent_tools.py still has two "(YAML's reading not checked)" labels:
- Item 096 paragraph, L46-L49: "Also rejected (YAML's reading not checked): a key with a tab before `#` and no value (`a\t#b:`); a column-0 item after the indented content of an earlier column-0 item; text split by `str.splitlines()` at \x0b, \x0c, \x1c, \x1d, \x1e, \x85, U+2028 or U+2029."
- Item 104 paragraph, L63-L67: "Not checked (YAML's reading not checked): text after a closed quote or flow value on a continuation line; a continuation that starts with `- ` outside `tools:`/`disallowedTools:`; plain values starting with `@`, `%` or the grave accent."

For each named shape: what does the test return, and what do the PyYAML loaders do? Each one then becomes one of three things:
- an agreement, stated as checked;
- a `kp` pin (known pass of a file PyYAML rejects);
- a `kf` pin (known fail-closed false error on a file PyYAML loads).

Each pin is named in the Item 119 paragraph, so `test_known_disagreements_named` (L807-L822) covers it (request L12, L16).

## Findings (one claim per line, each with [source URL] or UNVERIFIED)

### Repo (read only)
F1. The two labels are at tests/test_agent_tools.py L46-L49 (096) and L63-L67 (104). A1 counted 2 (logs/audit/2026-11-29-119.md L94-L96, P-1 L105-L109).
F2. The 119 guard: `KNOWN_RE = re.compile(r"\bk[pf]\d+_\w+")`. Every CASES id that fully matches it must appear in `__doc__` and the reverse. A `kp` entry must expect `({"Read","Write"}, None)` and a `kf` entry must expect an error (L807-L822). The ids in use are kf1 and kp1-kp4 (L786-L790), so new pins start at kf2 and kp5.
F3. The frontmatter lines come from `text.splitlines()` (L439). The closing marker is the first later line whose `.strip()` is `---` (L443).
F4. nk16 `a\t#b:` / `- x` / TOOLS already pins NO_KEY(2) (L667). PyYAML 6.0.1 (pure) measured ScannerError on `'a\t#b:\n- x\ntools: Read, Write'`. That was one version and one loader, labelled information only (work/096/05-build-report.md L125-L133).
F5. Real tree: all 7 files under .claude/agents have `---` on L1 and L5 (R1 Grep `^---$`). R1 searched .claude/agents for \x0b, \x0c, \x1c, \x1d, \x1e, U+0085, U+2028 and U+2029: 0 matches. The search for a `key: ` value starting with `@`, `%` or the grave accent matched only body line L8 of four files (the backticked `work/<ID>/...`), not any frontmatter line L2-L4. So no shape below is in a real agent file today.
F6. Side note: the module docstring is not a raw string (L1 opens with `"""`). So the `\t` in L47 and `\x0b` ... `\x85` in L49 are real control characters in `__doc__`, not backslash text. This is harmless for KNOWN_RE, because they are non-word characters next to the ids. A builder who writes new text with backslashes in that paragraph should know it. R1 reading (not run), UNVERIFIED until `repr(__doc__)` shows it.

### Python / YAML / PyYAML (primary)
F7. `str.splitlines()` breaks at \n, \r, \r\n, \v or \x0b, \f or \x0c, \x1c, \x1d, \x1e, \x85, \u2028 and \u2029 [https://mail.python.org/pipermail/python-checkins/2015-April/135329.html].
F8. YAML 1.2.2 c-printable excludes the C0 block x00-x1F except TAB, LF and CR [https://yaml.org/spec/1.2.2/]. So \x0b, \x0c, \x1c, \x1d and \x1e are not allowed anywhere in a YAML 1.2 stream.
F9. YAML 1.2.2 §5.4: "YAML version 1.1 did support the above non-ASCII line break characters" (x85, x2028, x2029). YAML 1.2 treats them as non-break characters [https://yaml.org/spec/1.2.2/].
F10. PyYAML reader: `NON_PRINTABLE = re.compile('[^\x09\x0A\x0D\x20-\x7E\x85\xA0-\uD7FF\uE000-\uFFFD\U00010000-\U0010ffff]')`, and `check_printable` raises ReaderError "unacceptable character #x%04x: special characters are not allowed" [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/reader.py]. So pure PyYAML rejects \x0b, \x0c and \x1c-\x1e anywhere and accepts \x85 (U+2028/9 fall in \xA0-\uD7FF).
F11. libyaml reader allows only 0x09, 0x0A, 0x0D, 0x20-0x7E, 0x85, 0xA0-0xD7FF, 0xE000-0xFFFD and 0x10000-0x10FFFF, otherwise "control characters are not allowed" [https://raw.githubusercontent.com/yaml/libyaml/master/src/reader.c]. So CSafeLoader should also reject the five C0 characters.
F12. PyYAML scanner treats '\r\n\x85\u2028\u2029' as line breaks (scan_to_next_token, scan_plain_spaces) [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. libyaml READ_LINE maps NEL to LF and keeps LS/PS as breaks [https://raw.githubusercontent.com/yaml/libyaml/master/src/scanner.c]. So both loaders read \x85, U+2028 and U+2029 as line breaks (YAML 1.1, F9), the same way splitlines does.
F13. PyYAML `check_plain` returns `ch not in '\0 \t\r\n\x85\u2028\u2029-?:,[]{}#&*!|>\'\"%@`'` (or a `-`/`?`/`:` followed by non-space). `check_directive` is true only at `self.column == 0`. Any other character gives "found character %r that cannot start any token" [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. So a plain value starting with `@`, `%` (not at column 0) or the grave accent is a ScannerError.
F14. libyaml refuses a plain-scalar start on `'-'`, `'%'`, `'@'` or `` '`' `` (among others), with "found character that cannot start any token" [https://raw.githubusercontent.com/yaml/libyaml/master/src/scanner.c].
F15. YAML 1.2.2: "The "@" (x40, at) and "`" (x60, grave accent) are reserved for future use." `c-indicator` includes them [https://yaml.org/spec/1.2.2/].
F16. PyYAML `scan_to_next_token` skips only `' '` (`while self.peek() == ' '`), and a source comment says tabs are not handled ("TODO: We need to make tab handling rules more sane"). `scan_plain_spaces` reads only `' '` and its comment says "We just forbid them completely" [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. R1 reading (not run): in `a\t#b:` the plain scalar `a` stops at the tab. The tab cannot start a token, so pure PyYAML gives ScannerError. This matches F4. The libyaml result for this shape is UNVERIFIED (item 106 measured that the two loaders disagree on tabs, L72-L73).
F17. PyYAML `scan_plain` continues a plain scalar onto the next line unless `self.column < indent` or the line starts with `#`. Its in-line loop breaks on `:` + blank and, only in flow context, on `,?[]{}` [https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py]. R1 reading (not run): in block context a continuation line that starts with `"`, `[`, `- `, `@`, `%` or the grave accent is plain text inside the scalar.

## Numbers used (show the math)
Probe table. "Test" is the R1 trace of `agent_tools(_fm(...))` (not run). "Loaders" is the R1 reading for 6.0.1 Safe / 6.0.3 Safe / 6.0.3 CSafe (not run). "Class" is the result if both are measured as predicted. All cells are UNVERIFIED until I2's probe prints them. Line numbers are frontmatter numbers (n = index + 2, L334).

| # | Label | Text (lines joined by `/`, then TOOLS) | Test (R1 trace) | Loaders (R1 reading) | Class |
|---|---|---|---|---|---|
| P1 | 096 tab-hash | `a\t#b:` | NO_KEY(2) (KEY_RE stops at `\t#`, L141) | Safe: ScannerError (F16); CSafe: rejects, UNVERIFIED | agree |
| P2 | 096 tab-hash (nk16 text) | `a\t#b:` / `- x` | NO_KEY(2) (L667) | 6.0.1 Safe ScannerError measured (F4); rest UNVERIFIED | agree |
| P3 | 096 col-0 item after content | `hooks:` / `- a` / `  b` / `- c` | NO_KEY(5) (`  b` sets prev_open False, L431; L363-L365) | load `{'hooks': ['a b', 'c']}` (F17; indentless seq) | kf |
| P4 | 096 col-0 item after content | `hooks:` / `- a: x` / `  b: y` / `- c` | NO_KEY(5) | load `{'hooks': [{'a':'x','b':'y'}, 'c']}` | kf (same root as P3) |
| P5 | 096 col-0 item after block content | `hooks:` / `- \|` / `  x` / `- c` | {Read, Write} (block lines `continue` before L431, so prev_open stays True) | load `['x\n', 'c']` | agree (shows the label is too wide) |
| P6 | 096 splitlines C0, split to continuation | `description: a\x0c  b` | {Read, Write} (`  b` is a plain continuation, like v7 L674) | ReaderError / "control characters are not allowed" (F10, F11) | kp |
| P7 | 096 splitlines C0, trailing | `name: x\x0c` | {Read, Write} (an empty line is skipped) | ReaderError / control characters (F10, F11) | kp |
| P8 | 096 splitlines C0, split to col 0 | `description: a\x0cb` | NO_KEY(3) | ReaderError (F10, F11) | agree |
| P9 | 096 splitlines NEL, inside quotes | `description: "a\x85b"` | UNCLOSED(2) | load `'a b'` (NEL is a break in a double-quoted scalar, folded, F12) | kf |
| P10 | 096 splitlines NEL, continuation | `description: a\x85  b` | {Read, Write} | load `'a b'` (F12, F17) | agree |
| P11 | 096 splitlines LS/PS | P9 and P10 with \u2028 and with \u2029 | as P9 / P10 | as P9 / P10 (F12) | as P9 / P10 |
| P12 | 104 text after closed quote, plain parent | `description: x` / `  "a" b` | AFTER(3) (VALUE_START_RE runs on every line, L341-L353) | load `'x "a" b'` (F17) | kf |
| P13 | 104 text after closed flow, plain parent | `description: x` / `  [a] b` | FLOW_AFTER(3) (L355-L360) | load `'x [a] b'` (F17) | kf |
| P14 | 104 closed quote only | `description: x` / `  "a"` | {Read, Write} | load `'x "a"'` | agree |
| P15 | 104 after closed quote, quoted parent | `description: "x"` / `  "a" b` | AFTER(3) (before NO_CONT) | reject (a second scalar where a key is due), UNVERIFIED | agree |
| P16 | 104 `- ` continuation, key parent | `description: x` / `  - y` | {Read, Write} (continuation branch L381-L387, no colon) | load `'x - y'` (F17) | agree |
| P17 | 104 `- ` continuation, item parent | `hooks:` / `- a` / `  - b` | {Read, Write} (prev = (0, False), L421-L422) | load `['a - b']` (F17) | agree |
| P18 | 104 `- ` continuation with colon | `description: x` / `  - y: z` | VALUE(3) | ScannerError "mapping values are not allowed" | agree |
| P19 | 104 `@` value | `description: @x` | {Read, Write} (`@` not in `&!*?:`, L346; `_node` no colon) | ScannerError "cannot start any token" (F13, F14) | kp |
| P20 | 104 `%` value | `description: %x` | {Read, Write} | ScannerError (F13: `%` not at column 0) | kp |
| P21 | 104 grave value | ``description: `x`` | {Read, Write} | ScannerError (F13, F14) | kp |
| P22 | 104 `@` item value | `hooks:` / `- @x` | {Read, Write} | ScannerError | kp (same root as P19) |
| P23 | 104 `@` on continuation (negative) | `description: x` / `  @y` | {Read, Write} | load `'x @y'` (F17: not a scalar start) | agree |
| P24 | 104 `@` inside value (negative) | `description: a@b` | {Read, Write} | load `'a@b'` | agree |

Counts. These are counts of rows in this table, not claims about all files:
- 24 rows. P11 stands for 4 texts (P9 and P10, each with LS and with PS), so the probe runs 27 texts.
- Predicted kp: P6, P7, P19, P20, P21, P22 = 6.
- Predicted kf: P3, P4, P9, P12, P13 = 5.
- Predicted agree: 13 rows.
- Pins are by shape root, not by row. For example, one kp for C0 split (P6 or P7) or both. R2/R3 choose. If every predicted pin is taken: kp5-kp10 and kf2-kf6, giving 6 + 5 = 11 new CASES entries. Today's tests/test_agent_tools.py count is not measured by R1 (A1 measured 206 at 01b9389, logs/audit/2026-11-29-119.md L40). Projection 206 + new CASES, not run.

Probe method (UNVERIFIED until run):
- Use the 119 probe shape: import `agent_tools`/`_fm` from the unedited file, print the test result, then run `yaml.load(fm, Loader)` for SafeLoader, and for CSafeLoader when `yaml.__with_libyaml__` is True (work/119/05-build-report.md L47-L69).
- For P6-P11, `fm` must be the raw text between the markers: `text.split("\n---\n")` on the `_fm` output, or the 03 text itself. Never `"\n".join(lines)` of the splitlines result, because that removes the separator under test. 119's equality assert (`"\n".join(lines) + "\n"` = 03 text, 05 L29) would then compare against the separator-stripped text. It must be replaced for these rows.
- Before the loader call, print `repr(fm)` so the separator shows in the log.

## Fit for a ~$3k account
Test-only: tests/test_agent_tools.py (module docstring, maybe CASES). It changes no strategy rule, order, premium, dividend, tax, commission or liquidity input. The $3k limits (100 shares only under ~$30, assignment and early exercise, short-term gains, bid/ask, open interest) therefore do not apply. The value is that the agent-tools drift test states truthfully what it does on 11 more named shapes, and the 119 guard sees the next parser change that moves them (RI-002). No real agent file has any shape here (F5), so no live hole opens or closes. Research, not financial advice.

## Open questions
1. Pin or fix the predicted kp rows (P6/P7 C0 split, P19-P22 `@`/`%`/grave)? Both are fail-open in the RI-002 direction.
   - Fix candidates, R1 idea only, not traced against all CASES:
     - (a) Treat any of \x0b, \x0c, \x1c, \x1d, \x1e in the raw text as an error before splitlines.
     - (b) Add `@`, `%` and the grave accent to the START set at L346, with a negative fixture P24 (RI-012).
   - Either fix renames its ids out of kp (F2). The request allows pinning only (L7, "pin it like 119"). R2/R3 call.
2. Once measured, should the docstring keep any agree rows as "checked against PyYAML 6.0.1 and 6.0.3" text, as 115's paragraph does (L105-L106)? Should an agree row with no fixture today (P1, P5, P10, P14, P16, P17, P23, P24) get an ordinary CASES entry? It would not be a kp/kf id, so the 119 guard ignores it.
3. P5 shows the 096 wording "a column-0 item after the indented content of an earlier column-0 item" is wider than what the test rejects (block-scalar content does not count). Once measured, the replacement text should name the plain/compact-map shape (P3/P4), not the general one.
4. P15's loader message, and every CSafeLoader result for P1, are R1 guesses. If a measured result differs from this table, I2 reports it and the table value is dropped (no third "not checked" state, request L16).
5. A1's P-1 idea (logs/audit/2026-11-29-119.md L108-L109): a check that the count of "YAML's reading not checked" only goes down. After this item the expected count is 0, so a plain `assert "reading not checked" not in __doc__` would do. That is R2's call, and it is a guardrail text change that needs the person's OK in PR review.
6. RI-002: near miss, not counted (request L14). No GUARDED condition changes.
