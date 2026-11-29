# 03 Research hand-off - 126
Status: READY

Type BUG, Scope FULL (request.md). Test-only: tests/test_agent_tools.py (module docstring, CASES, one new test). No parser function changes, and nothing in ccbot/, config/, scripts/, templates/ or .claude/agents changes. R3 has no shell, so it ran no test, regex, PyYAML call or git command. Repo facts come from Read/Grep on branch daily-fixes/2026-11-29 (2026-11-29) and are cited as path:line. Every test result in this file is an R3 hand trace of the code as read (Self-check). External sources were fetched again with WebFetch on 2026-11-29, as R2 L3 asked. Orchestrator fact: PyYAML 6.0.3 is installed here (`python3 -c "import yaml;print(yaml.__version__)"`, 2026-11-29 23:40 UTC). 6.0.1 is the system copy that 119 ran under `-I` (work/119/05-build-report.md L52). **Every loader verdict below is a prediction until I2's step 1 prints it.** Step 1 gates steps 2-6 (rule D-P).

Scope call (orchestrator): pin-only, plus the "not checked" guard test (R2 FOR 3). R2's FOR 1 printable-set check is not built. It is listed under Follow-up for the person.

Recurring issues checked (item 013; logs/recurring-issues.md read first). Open and ESCALATED entries:
- RI-001 (ESCALATED): every selector has a computed count in the Feasibility column (probe rows 35; kp/kf ids 5 → 14; ag ids 0 → 6; "not checked" in `__doc__` 3 → 0; real tree 0 of 21 frontmatter lines, by R3 Grep). Nowhere does this file say "every" or "always" without a count.
- RI-014 (OPEN): no git or clone path is touched. Not applicable.
- RI-016 (OPEN): step 5 has a BASE row (unmutated file, exit 0, the same collected ids as every mutant row) and a sha256 file check per row. A kill counts only for an id that passes in BASE.
- GUARDED entries also checked:
  - RI-002: this item is a near miss and is not counted (request L14). No unmeasured verdict becomes a docstring claim or a fixture. kp pins record files PyYAML rejects as passing (the RI-002 direction). They are named, so the 119 guard sees them, and fixing one is a later fix (Follow-up).
  - RI-004/RI-005: each fixture's expected result and line number is re-derived from the code in the Self-check.
  - RI-006: totals come from check_handoff (orchestrator). I2 pastes the mutant count as the runner's `ROWS n` line.
  - RI-010: the orchestrator writes the log line. The rule text vs fixtures list (item 121) covers every new docstring clause.
  - RI-012: the new guard matches a fixed phrase over the whole whitespace-normalised docstring. It does not classify an error from free text. The ag5/ag6 fixtures are the negatives for any later `@` fix (`@` that is not at a value start).
  - RI-015: probe and mutant runs set PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (or `-I -B -X pycache_prefix=`), and paste the `True <dir>` line.
- Not applicable: RI-003 (calendar), RI-007 (Scope FULL, all steps run), RI-008 (no new syntax beyond 3.10), RI-009 (build on this branch; other items' uncommitted files are named in 05, never touched), RI-011 (no branch diff), RI-013 (no realtest change).

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: the two labels are at tests/test_agent_tools.py L46-L49 (096) and L63-L67 (104); A1 counted 2 | tests/test_agent_tools.py L46-L49, L63-L67 (read); logs/audit/2026-11-29-119.md L94-L96, L105-L109 | VERIFIED | – |
| 01 F2: KNOWN_RE `\bk[pf]\d+_\w+`; ids must match both ways; kp expects ({Read, Write}, None), kf an error; ids in use kf1, kp1-kp4, so new pins start at kf2/kp5 | tests/test_agent_tools.py L786-L790, L807-L822; R3 Grep `\bk[pf]\d+_` (5 CASES lines + 5 docstring lines) | VERIFIED | – |
| 01 F3: frontmatter lines from `text.splitlines()` (L439); closing marker is the first later line whose `.strip()` is `---` (L443) | tests/test_agent_tools.py L439, L443 | VERIFIED | – |
| 01 F4: nk16 pins NO_KEY(2) (L667); 6.0.1 pure measured ScannerError on `'a\t#b:\n- x\ntools: Read, Write'`, one version, information only | tests/test_agent_tools.py L667; work/096/05-build-report.md L125-L133 | VERIFIED | – |
| 01 F5: 7 agent files have `---` on L1 and L5; 0 of the C0/NEL/LS/PS characters; a `key: ` value starting `@`/`%`/grave appears only on body L8 | R3 Grep on .claude/agents, 2026-11-29: `^---$` = L1/L5 in 7 files; `[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f\x{2028}\x{2029}]` = 0; `^[A-Za-z]+: *[@%`]` and `^[ \t-]` hits only on L8+ body lines | VERIFIED | – |
| 01 F6: the module docstring is not a raw string, so `\t` (L47) and `\x0b`...`\x85` (L49) are real control characters in `__doc__` | tests/test_agent_tools.py L1 (`"""`, no `r` prefix); Python string-literal escapes | VERIFIED | New docstring text names characters in words (step 3) |
| 01 F7: `str.splitlines()` splits at \n, \r, \r\n, \x0b, \x0c, \x1c, \x1d, \x1e, \x85, U+2028, U+2029 | https://mail.python.org/pipermail/python-checkins/2015-April/135329.html (WebFetch 2026-11-29: the table, row by row) | VERIFIED | – |
| 01 F8: YAML 1.2.2 excludes the C0 block x00-x1F except TAB, LF, CR | https://yaml.org/spec/1.2.2/ §5.1 (WebFetch: "The allowed character range explicitly excludes the C0 control block x00-x1F (except for TAB x09, LF x0A and CR x0D which are allowed).") | VERIFIED | – |
| 01 F9: §5.4 "YAML version 1.1 did support the above non-ASCII line break characters"; 1.2 treats them as non-break | same URL §5.4 (WebFetch: "...; however, JSON does not." and "YAML treats them as non-break characters as of version 1.2") | VERIFIED | – |
| 01 F10: PyYAML NON_PRINTABLE regex and check_printable raising ReaderError "unacceptable character #x%04x: special characters are not allowed" | https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/reader.py (WebFetch: regex verbatim; `raise ReaderError(..., 'unicode', "special characters are not allowed")`) | WRONG | Fixed: the regex and "special characters are not allowed" are verbatim. The "unacceptable character #x%04x" prefix was not in the fetched text, so it is dropped. No message text goes into the docstring anyway |
| 01 F11: libyaml reader allows 0x09, 0x0A, 0x0D, 0x20-0x7E, 0x85, 0xA0-0xD7FF, 0xE000-0xFFFD, 0x10000-0x10FFFF, else "control characters are not allowed" | https://raw.githubusercontent.com/yaml/libyaml/master/src/reader.c (WebFetch: condition and message verbatim) | VERIFIED | – |
| 01 F12: PyYAML scanner treats '\r\n\x85\u2028\u2029' as breaks; libyaml READ_LINE maps NEL to LF and keeps LS/PS as breaks | https://raw.githubusercontent.com/yaml/pyyaml/main/lib/yaml/scanner.py (WebFetch: `'\0\r\n\x85\u2028\u2029'` in scan_to_next_token, scan_plain_spaces); https://raw.githubusercontent.com/yaml/libyaml/master/src/scanner.c (`/* NEL -> LF */`, `/* LS\|PS -> LS\|PS */`) | VERIFIED | – |
| 01 F13: check_plain excludes `-?:,[]{}#&*!\|>'"%@` and the grave accent at a token start; check_directive true only at column 0; else "found character %r that cannot start any token" | scanner.py (WebFetch: all three verbatim) | VERIFIED | – |
| 01 F14: libyaml refuses a plain start on '-', '%', '@', '`' (among others), "found character that cannot start any token" | scanner.c (WebFetch: the comment list and message verbatim) | VERIFIED | – |
| 01 F15: YAML 1.2.2 "The "@" (x40, at) and "`" (x60, grave accent) are reserved for future use."; c-indicator includes c-reserved | yaml.org/spec/1.2.2 §5.3 (WebFetch, verbatim; production [22] ends `[c-reserved] # '@' '`'`) | VERIFIED | – |
| 01 F16: PyYAML tab handling ("TODO: We need to make tab handling rules more sane", "We just forbid them completely"); pure PyYAML gives ScannerError on `a\t#b:`; the libyaml result is UNVERIFIED | scanner.py (WebFetch: both comments verbatim); measured 6.0.1 on the nk16 text (F4) agrees | VERIFIED | CSafeLoader stays a prediction (step 1) |
| 01 F17: scan_plain continues unless `self.column < indent` or a `#` follows spaces; breaks on `:` + blank, and on `,?[]{}` only in flow context | scanner.py (WebFetch: `or (not self.flow_level and self.column < indent)`, `self.peek() == '#'`, `or (self.flow_level and ch in ',?[]{}')`) | VERIFIED | – |
| 01 P1, P2 test result: NO_KEY(2) | R3 trace (Self-check 11): KEY_RE stops at `a` (tab before `#`, L141), no `:` → L366-L367 | VERIFIED | – |
| 01 P3, P4 test result: NO_KEY(5) | R3 trace (Self-check 1, 11): the indented line 4 sets prev_open False (L431), so `- c` hits L363-L365 | VERIFIED | – |
| 01 P5 test result `hooks:` / `- \|` / `  x` / `- c` → {Read, Write} ("block lines `continue` before L431") | R3 trace (Self-check 11): `- \|` gives col 2, so block = 2; `  x` has ind 2, which is not > 2, so the block ends at L370-L372; L431 sets prev_open False → NO_KEY(5) | WRONG | Fixed (as R2 FOR 2 says): P5a (2 spaces) → NO_KEY(5), a kf-class info row of the same root as kf2. P5b (`   x`, 3 spaces) → {Read, Write}, an agree-class info row |
| 01 P6, P7, P8 test results: {Read, Write}, {Read, Write}, NO_KEY(3) | R3 trace (Self-check 4, 7, 11): splitlines makes `  b` (continuation), `` (blank, skipped) and `b` (column 0, no key) | VERIFIED | – |
| 01 P9, P10 test results: UNCLOSED(2), {Read, Write} | R3 trace (Self-check 2, 8): splitlines cuts `description: "a` before its closing quote; P10 as P6 | VERIFIED | – |
| 01 P11: the LS/PS texts behave "as P9 / P10" in the loaders, with values like `'a b'` | scanner.py scan_line_break (WebFetch: `'\r\n\x85'` → `'\n'`, `'\u2028\u2029'` returned as is) and scan_plain_spaces / flow-scalar folding (`if line_break != '\n': chunks.append(line_break)`) | WRONG | Fixed: the load/raise class is unchanged (P9-LS/PS predicted to load, P10-LS/PS predicted to load and agree), but the predicted value keeps the character (`'a\u2028b'`), not `'a b'`. Info rows only, and no value goes into the docstring |
| 01 P12, P13 test results: AFTER(3), FLOW_AFTER(3) (VALUE_START_RE runs on every line) | R3 trace (Self-check 3): L341-L360 run before the continuation branch | VERIFIED | – |
| 01 P14, P15 test results: {Read, Write}; AFTER(3) before NO_CONT | R3 trace (Self-check 9, 11) | VERIFIED | – |
| 01 P16, P17, P18 test results: {Read, Write}, {Read, Write}, VALUE(3) | R3 trace (Self-check 10, 11): continuation branch L381-L387; `_plain_colon('- y: z')` true | VERIFIED | – |
| 01 P19-P22 test results: {Read, Write} (`@`, `%`, grave not in START, L346) | R3 trace (Self-check 6, 11) | VERIFIED | – |
| 01 P23, P24 test results: {Read, Write} | R3 trace (Self-check 10) | VERIFIED | – |
| 01 table loader column and Class column (all rows), as facts | R1 reading, not run | UNSUPPORTED | Fixed: each is a step 1 prediction with the fixed outcome rule D-P. Nothing is built until all 35 rows print as predicted |
| 01 Counts: 24 rows; P11 stands for 4 texts, so 27 texts | arithmetic: 24 − 1 + 4 = 27 | VERIFIED | The map probes 35 texts: 27 + P5b + the VT/FS/GS/RS variants of P6 (4) + R2's H-2a, H-2b, H-3 (3) = 35 |
| 01 Counts: predicted kp 6, kf 5, agree 13 | 01 table with P5 corrected (row above) | WRONG | Fixed: P5 (2 spaces) is kf, so kp 6, kf 6, agree 12 over the 24 rows. The map pins 9 roots (Decisions D2) |
| 01 Counts: "kp5-kp10 and kf2-kf6, 11 new CASES"; projection 206 + new CASES | 01 L83; A1 206 at 01b9389 (119 audit L40) | WRONG | Fixed: 9 pins (kf2-kf5, kp5-kp9) + 6 agreement fixtures + 1 guard test = F0 + 16, where F0 is I2's own base (other items share the branch) |
| 01 probe method: 119 probe shape; load the raw text between the markers, never `"\n".join(lines)` of the split result; print `repr(fm)` | work/119/05-build-report.md L29, L47-L69 | VERIFIED | Step 1 builds `fm` from the `_fm` arguments and asserts `_fm(*args, TOOLS) == "---\n" + fm + "---\nbody\n"` |
| 01 Fit: test-only; no $3k strategy limit applies; no real file has a probed shape | request; F5 row | VERIFIED | – |
| 01 OQ1 fix candidates (a) reject C0 before splitlines, (b) add `@`/`%`/grave to START at L346 with negative P24 | R1 idea, not traced; R2 FOR 2 shows (b) would give START(3) on P23 | UNSUPPORTED | Removed. Not taken (pin-only scope). (b) needs the check moved, see Follow-up |
| 01 OQ2: agree rows with no fixture could get ordinary CASES entries | templates/research-handoff.md L19 (item 121: a docstring clause no fixture speaks about gets one) | VERIFIED | Taken in part: only the agreements the new docstring text states get a fixture (ag1-ag6, plus the existing nk16). Every other agree row is a 05 info row with no docstring line |
| 01 OQ3: block-scalar content does not count toward the 096 shape | R3 trace (Self-check 11) | WRONG | Fixed: content at the item's node column counts (P5a → NO_KEY(5)); only content past it is skipped (P5b passes). The new kf2 text names only the plain-line shape it pins |
| 01 OQ5: a check that "reading not checked" goes to 0 | logs/audit/2026-11-29-119.md L108-L109; tests/test_agent_tools.py L46, L63, L64 | VERIFIED | Built as R2 FOR 3, whitespace-normalised (row below) |
| 01 RI section: 126 is listed as an RI-002 near miss; RI-003/007/009/011/013/014 do not apply | logs/recurring-issues.md L25 ("126, 128 opened") | VERIFIED | – |
| 02 L9: on 119's probe 6.0.1 CSafeLoader was absent | logs/audit/2026-11-29-119.md L57, L91 | VERIFIED | – |
| 02 L10: 119's R2 asked for these labels to be probed (AGAINST 2, hole 7) | work/119/02-improvements.md L41, L76 | VERIFIED | – |
| 02 L11: a PyYAML match is not a runtime match | work/119/02-improvements.md L36; work/115/02-improvements.md L34-L36 | VERIFIED | – |
| 02 L13: 096 measured one shape on one loader, information only | work/096/05-build-report.md L125-L133 | VERIFIED | – |
| 02 L14: "the last full-search R2 line is 129 today (L10)" | logs/research/2026-11-29.md L10-L15 | WRONG | Fixed: at R2's time the last full-search lines were 127, 128, 124, 125 (L12-L15, latest 125 at 23:36). Every one used German, Korean and Portuguese, so French, Italian and Turkish are still unused and the choice stands |
| 02 L14: 119 used French, Russian, Dutch | work/119/02-improvements.md L81 | VERIFIED | – |
| 02 FOR 1: `description: a\x01b` gives {Read, Write}; \x01 is not a splitlines break; both loaders' printable sets are identical | R3 trace (Self-check 5); F7, F10, F11 rows | VERIFIED | Pinned as kp6 (the fallback) |
| 02 FOR 1: every C0 except tab/LF/CR, DEL and C1 except \x85 is predicted to be a known pass | R3 trace: \x0b, \x0c, \x1c-\x1e are splitlines breaks, so a split to column 0 gives NO_KEY (ag1, P8) | WRONG | Fixed: narrowed. kp6's clause names only C0 characters other than tab, LF and CR that splitlines does not split at, inside a plain value. DEL (H-2b) and an indented \x1f line (H-3) are info rows |
| 02 FOR 1: `str.strip()`/whitespace = Zs or bidi WS, B, S; U+001F is class S | https://yaobinwen.github.io/2020/12/12/What-is-a-whitespace-in-Python.html (WebFetch: definition verbatim; U+001F in the S table) | VERIFIED | – |
| 02 FOR 1 / H-3: an indented line holding only \x1f is blank to the test (L368) | R3 trace (Self-check 11): VALUE_START_RE finds no `\S` (\x1f is whitespace), and `t = line.strip()` is "" | VERIFIED | Info row H-3 (same root as kp6) |
| 02 FOR 1: R2 Grep over .claude/agents for the non-printable class: 0 matches | R3 Grep (F5 row): 0 | VERIFIED | – |
| 02 FOR 1 fix: printable-set check on `splitlines(keepends=True)` text, fixtures cc1-cc5, mutant | R2 design, not traced against all CASES | UNSUPPORTED | Removed from the map (orchestrator scope call: pin-only). Listed under Follow-up as an idea for the person |
| 02 FOR 1 fallback: `kp5_c0_split_continuation` (P6), `kp6_c0_inline` (`a\x01b`), P7 an info row of the same root | R3 trace (Self-check 4, 5) | VERIFIED | Taken |
| 02 FOR 2: P5 mis-traced; sc2 passes because `  x` is a structure line, sc1 gets INDENT(5) because `  x` put level 2 on the stack | R3 trace (Self-check 11); tests/test_agent_tools.py L747-L748 | VERIFIED | – |
| 02 FOR 2: PyYAML loads P5a and P5b as `{'hooks': ['x\n', 'c']}` | R2 prediction | UNSUPPORTED | Fixed: P5a and P5b are step 1 info rows, predicted to load |
| 02 FOR 2: pins kf2 (P3), kf3 (P9), kf4 (P12), kf5 (P13), by root | R3 trace (Self-check 1-3) | VERIFIED | – |
| 02 FOR 2: `@`/`%`/grave pins "become kp8-kp10 if FOR 1's fallback takes kp5/kp6" | arithmetic: the fallback takes 2 ids, kp5 and kp6, so the next three are kp7, kp8, kp9 | WRONG | Fixed: `kp7_at_value`, `kp8_percent_value`, `kp9_grave_value` |
| 02 FOR 2: adding `@`/`%`/grave to START at L346 would fire on continuation and block-content lines (P23 → START(3)) | tests/test_agent_tools.py L341-L347 run before L369; R3 trace: VALUE_START_RE on `  @y` gives c = `@` at s = 2 | VERIFIED | – |
| 02 FOR 2: each pin's docstring line gives no PyYAML message text and keeps "That does not show..." | tests/test_agent_tools.py L127; 119 AGAINST 2 | VERIFIED | – |
| 02 FOR 3: "not checked" appears only at L46 and L63-L64 | R3 Grep `(?i)not checked` on tests/test_agent_tools.py: L46, L63, L64 (3 occurrences, all in the docstring) | VERIFIED | – |
| 02 FOR 3: guard `assert "not checked" not in __doc__.lower()` | R3 check of the design: a label wrapped across lines ("not" / "checked") would pass it, and under `-OO` `__doc__` is None (AttributeError, not a named failure) | WRONG | Fixed: assert `__doc__ is not None`, then test the lower-cased, whitespace-joined text. Mutants U1 (capitalised) and U2 (wrapped) show both parts are needed (Self-check 14) |
| 02 FOR 3 counts: 219 / 216 / 218 from base 206 | arithmetic: 206 + 13 = 219; 206 + 10 = 216; 206 + 12 = 218 | VERIFIED | The map's option is F0 + 16 (Self-check 15) |
| 02 AGAINST 1: scope beyond "pin it like 119"; a 140-line hand parser whose docstring lists 7 items | request L7; tests/test_agent_tools.py L295-L434 (`_node` + `_frontmatter_error` = 140 lines), L324 | VERIFIED | – |
| 02 AGAINST 2: npm `yaml`: "...are no longer considered line-break characters."; libyaml wiki: "libyaml still considers those characters as line breaks." | https://deno.land/x/yaml@v2.4.1/docs/10_yaml_syntax.md ; https://github.com/yaml/libyaml/wiki/YAML-1.2 (WebFetch 2026-11-29, both verbatim) | VERIFIED | Docstring lines say "PyYAML", never "YAML" |
| 02 AGAINST 2: under a YAML 1.2 reader P9 loads as `'a\x85b'`, P10 as one line, `name: x` + NEL + `tools: Bash` is one value | R2 reasoning, not run, no reader named | UNSUPPORTED | Removed. Only the wording rule (row above) is kept |
| 02 AGAINST 2: pure PyYAML "special characters are not allowed", libyaml "control characters are not allowed" | F10, F11 rows | VERIFIED | – |
| 02 AGAINST 2: "SnakeYAML adds '(Do not use @ for indentation)'"; "Symfony says 'The reserved indicator "@" cannot start a plain scalar'" | https://www.cnblogs.com/bayu/articles/17080121.html (message verbatim; the page is about a Spring Boot application.yml and names no library); getgrav search-result title (no library named) | WRONG | Fixed: "a Spring Boot application's YAML reader" and "the reader quoted on the Grav forum". The messages are verbatim. Nothing from them reaches the map |
| 02 AGAINST 3: the class column stays predicted; probe hazards (raw text, `repr(fm)`); new docstring text names characters in words | work/119/05-build-report.md L29; F6 row | VERIFIED | – |
| 02 table English: "`@`, '`' (backtick) Reserved characters" with `%` not in that list; Grav title "The reserved indicator "@" cannot start a plain scalar; you need to quote the scalar at line 1 (near "@extends:")" | https://blogs.perl.org/users/tinita/2018/03/strings-in-yaml---to-quote-or-not-to-quote.html (WebFetch: verbatim, `%` shown inside a plain scalar); WebSearch 2026-11-29 (discourse.getgrav.org title verbatim) | VERIFIED | – |
| 02 table Mandarin Chinese: error text and "这是因为为了避免与`SpringBoot`的变量冲突..." with its translation | https://www.cnblogs.com/bayu/articles/17080121.html (WebFetch: both verbatim, including the original's "mavne" typo) | VERIFIED | Translation correct |
| 02 table Spanish: three quotes; "folk lists ... say results vary by version and loader" | https://tecnoyfoto.com/buenas-practicas-en-el-uso-de-variables-en-yaml (WebFetch: three quotes verbatim) | WRONG | Fixed: the quotes and translations are correct, but "puede variar según la versión y el cargador" is about reading booleans (on/NO), not about results in general. Background only |
| 02 table Japanese: three quotes; AWS CodeBuild | https://qiita.com/tsubasaogawa/items/ae620f6f3fcf1373a20e (WebFetch: verbatim; title "CodeBuild の buildspec.yml で `YAML_FILE_ERROR ...`") | VERIFIED | Translation correct |
| 02 table French: "Les caractères de tabulation ne sont pas autorisés par défaut pour assurer la portabilité sur différents systèmes" / "il faut respecter ces règles de syntaxe et vérifier que le fichier est valide." | https://www.redhat.com/fr/topics/automation/what-is-yaml (WebFetch 2026-11-29 returned the first quote only up to "portabilité", and the second verbatim) | WRONG | Fixed: the first quote is cut to "...pour assurer la portabilité" (the confirmed part). Translation correct. Background only |
| 02 table Italian: "Le tabulazioni romperanno semplicemente il tuo script YAML." / "Usa le virgolette per stringhe che contengono caratteri speciali o spazi." | https://www.datacamp.com/it/blog/what-is-yaml (WebFetch: both verbatim) | VERIFIED | Translation correct |
| 02 table Turkish: two quotes; the folk rule "a comment can start anywhere" is wrong (`a#b: c` is the key `a#b`) | https://dev.to/enesgerem/yaml-1men (WebFetch: both verbatim); tests/test_agent_tools.py L39-L40, L666; work/096/05-build-report.md L129 (measured `{'a#b': 'c'}`) | VERIFIED | Translation correct. The reworded 096 text keeps the space/tab-before-`#` rule (it is not edited) |
| 02 sources tried: PyYAML tests/data invalid-starting-character supports P19 | R2 did not read the error file; R3 did not fetch it | UNSUPPORTED | Removed. Not needed: kp7 rests on F13/F14 and the step 1 measurement |
**Totals:** 75 rows checked → **56 VERIFIED as-is**, **15 fixed**, **4 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
1. 01 OQ1 fix candidates (a) and (b). Not traced; not taken. (b) would hit P23 (R2 FOR 2).
2. 02 FOR 1 fix (printable-set check, cc1-cc5, its mutant). Out of scope (pin-only). The idea goes to the person as a follow-up, not to 04.
3. 02 AGAINST 2: what a YAML 1.2 reader would load for P9/P10/NEL texts. Not run, no reader named.
4. 02 sources tried: PyYAML invalid-starting-character supports P19. Not read.

None of these may appear in 04/05/06 as a rule, a fixture or a YAML fact.

## Decisions
- D1, scope: pin-only (orchestrator), plus the "not checked" guard. No parser function changes. Every shape the two labels name is probed in step 1. Each disagreement root becomes a kp/kf pin named in the Item 119 paragraph. Each agreement the new text states gets an ordinary fixture (item 121). The other rows are 05 info rows. Both labels are removed.
- D2, pins (one id per root; the same-root rows are info rows):
  - `kf2_col0_item_after_plain` (P3; P4, P5a same root)
  - `kf3_nel_in_double_quote` (P9; P9-LS, P9-PS same root)
  - `kf4_text_after_quote_on_cont` (P12)
  - `kf5_text_after_flow_on_cont` (P13)
  - `kp5_c0_split_continuation` (P6; P7 and the VT/FS/GS/RS variants same root)
  - `kp6_c0_inline` (H-2a `a` U+0001 `b`; H-2b DEL and H-3 indented U+001F: same mechanism, outside the clause)
  - `kp7_at_value` (P19; P22 same root), `kp8_percent_value` (P20), `kp9_grave_value` (P21)
- D3, agreement fixtures (ordinary ids that KNOWN_RE ignores, Self-check 12): `ag1_ff_split_to_col0` (P8), `ag2_nel_continuation` (P10), `ag3_text_after_quote_quoted_parent` (P15), `ag4_dash_continuation` (P16), `ag5_at_on_continuation` (P23), `ag6_at_inside_value` (P24). The existing nk16 covers the tab-hash clause (P2).
- D4, NEL/LS/PS: docstring lines say "PyYAML" (YAML 1.1 behaviour), never "YAML" (R2 AGAINST 2). LS/PS rows are info rows only.
- D-P, probe rule (as 119):
  - Step 1 runs before any edit. The probe text, loader and version are never edited to match a prediction.
  - Each of the 35 rows has a predicted test result (R3 trace) and a predicted verdict (loads / raises any `yaml.YAMLError`) that must hold in all three runs (6.0.1 Safe, 6.0.3 Safe, 6.0.3 CSafe).
  - If every row prints as predicted, build steps 2-6 word for word.
  - If any row differs (test result, or any one loader), stop: nothing is edited and 03 goes back to R3 with the printout. A raise other than a `yaml.YAMLError`, a missing loader run, or a missing version line also stops. No row is silently moved between pin, agreement and info.
  - A measured result that contradicts text this 03 fixes word for word is a Deviation that sends 03 back to R3 (templates/build-plan.md Info rows line, item 119).

## Implementation map
In table cells `\|` stands for a plain `|`. F0 = I2's own pass count for tests/test_agent_tools.py before step 2, and S0 = I2's own suite count (other items share the branch).

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | PyYAML probe in I2's scratch dir, before any edit. Two runs as in 119: (i) `python3 -I -B -X pycache_prefix=<scratch>/iso probe.py` (system 6.0.1, pure); (ii) the user site with PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX (6.0.3, libyaml). For each row of the PROBE list below: `fm = "\n".join(args + ["tools: Read, Write"]) + "\n"`; assert `_fm(*args, TOOLS) == "---\n" + fm + "---\nbody\n"`; print `repr(fm)`, today's `agent_tools(_fm(*args, TOOLS))`, then per loader `loads <repr>` or `<ExceptionClass>`. Use `yaml.SafeLoader`, and `yaml.CSafeLoader` when `yaml.__with_libyaml__`. Print `yaml.__version__`, `__with_libyaml__`, and the RI-015 env line | scratch dir; unedited tests/test_agent_tools.py | probe table in 05 (row, repr, test result, predicted, 3 loader results, = or ≠) | D-P: all 35 rows equal their predicted test result and verdict in all three runs. Run (i) prints `6.0.1 False` and run (ii) prints `6.0.3 True`. 6.0.1 CSafe prints "not measured (CSafeLoader absent, 6.0.1)". Any ≠ → stop, 03 back to R3. I3 re-runs the probe and its table must equal 05's | 35 texts: 9 pin, 7 agreement, 19 info. Measured before: only the nk16 text, on 6.0.1 Safe (096/05 L130). Every outcome has a defined result (D-P) |
| 2 | tests/test_agent_tools.py CASES. (a) After the `"kk2_plain_on_open_item": (` entry (found by text), insert the comment and 6 ag entries (block AG below). (b) After the `"kp4_block_blank_wider": (` entry, insert 9 pin entries (block PINS below). No parser change | step 1 all = | 15 cases | `pytest tests/test_agent_tools.py` → `F0 + 15 passed`, 0 failed. Each case pins today's traced result (Self-check 1-10) | kp/kf ids in CASES: 5 today (L786-L790) → 14. ag ids: 0 → 6 (R3 Grep `"ag\d`: 0). Real tree: 0 of 21 frontmatter lines (7 files × L2-L4) has any probed shape (F5 row) |
| 3 | Same file, module docstring. Do the three text edits A, B, C below. Then re-wrap only the edited paragraphs (096, 104, 119) at ≤ 77 columns, with each backtick span unbreakable (as in 119/05 L9). Name characters in words, with no backslash escapes | step 2 ids | docstring | 05 runs `ast.get_docstring` (flattened) and shows: each edited paragraph equals 03's text; all 14 kp/kf ids occur in `__doc__`; `test_known_disagreements_named` passes; `"\\" not in` each of the three new texts | `KNOWN_RE.findall(__doc__)` set: 5 → 14, = CASES (Self-check 12) |
| 4 | Same file, after `test_known_disagreements_named`: add `test_no_unprobed_label` (code below) | file after step 3 | 1 test | `pytest tests/test_agent_tools.py` → `F0 + 16 passed`, 0 failed | "not checked" in the normalised `__doc__`: 3 today (L46, L63, L64) → 0 after step 3 (Self-check 13) |
| 5 | Mutants on a scratch copy (worktree inside I2's scratch dir), each an exact before → after string, asserted to match exactly once. The file is restored from bytes with a sha256 check per row, and each run uses PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX. BASE (unmutated): exit 0, the same collected ids as every row. U1: `"""\nimport re` → `Not checked.\n"""\nimport re`. U2: `"""\nimport re` → `not\nchecked.\n"""\nimport re`. K1: `` `kp5_c0_split_continuation` `` → `` `x` ``. K2: `"kf2_col0_item_after_plain": (` → `"ag7_col0_item_after_plain": (`. K3: two edits, `` `kp7_at_value` `` → `` `kf6_at_value` `` and `"kp7_at_value": (` → `"kf6_at_value": (` | file after step 4 | kill table in 05: failed ids (junit XML), message, pytest line, runner's `ROWS 5` line and BASE line | Each row has exactly 1 failed, F0 + 15 passed. U1, U2: `test_no_unprobed_label`. K1: guard `docstring ids != CASES ids: ['kp5_c0_split_continuation']`. K2: guard `... ['kf2_col0_item_after_plain']`. K3: guard `kf entry expects a pass: kf6_at_value`. A different set or message is a Deviation (paste the output). 0 failed → stop, back to R3 | 5 rows (`ROWS 5`) + BASE; 5 predicted killed, 0 equivalent (Self-check 14) |
| 6 | Full suite and real tree | repo | pytest line | `pytest` → `S0 + 16 passed`, the same skipped count as S0, and no new failure. `test_no_shell_agents_leave_commands_to_orchestrator` passes | Real tree: 7 files, 21 frontmatter lines, results unchanged (no parser change) |

PROBE list for step 1. Python literals: args go to `_fm(*args, TOOLS)`. "pass" = `({"Read", "Write"}, None)`. Verdict = loads / raises in all three runs:
```
# pins
("kf2 P3",   ["hooks:", "- a", "  b", "- c"],          NO_KEY(5),     "loads")
("kf3 P9",   ['description: "a\x85b"'],                UNCLOSED(2),   "loads")
("kf4 P12",  ["description: x", '  "a" b'],            AFTER(3),      "loads")
("kf5 P13",  ["description: x", "  [a] b"],            FLOW_AFTER(3), "loads")
("kp5 P6",   ["description: a\x0c  b"],                pass,          "raises")
("kp6 H-2a", ["description: a\x01b"],                  pass,          "raises")
("kp7 P19",  ["description: @x"],                      pass,          "raises")
("kp8 P20",  ["description: %x"],                      pass,          "raises")
("kp9 P21",  ["description: `x`"],                     pass,          "raises")
# agreements (fixture)
("nk16 P2",  ["a\t#b:", "- x"],                        NO_KEY(2),     "raises")
("ag1 P8",   ["description: a\x0cb"],                  NO_KEY(3),     "raises")
("ag2 P10",  ["description: a\x85  b"],                pass,          "loads")
("ag3 P15",  ['description: "x"', '  "a" b'],          AFTER(3),      "raises")
("ag4 P16",  ["description: x", "  - y"],              pass,          "loads")
("ag5 P23",  ["description: x", "  @y"],               pass,          "loads")
("ag6 P24",  ["description: a@b"],                     pass,          "loads")
# info rows (05 only)
("P1",       ["a\t#b:"],                               NO_KEY(2),     "raises")
("P4",       ["hooks:", "- a: x", "  b: y", "- c"],    NO_KEY(5),     "loads")
("P5a",      ["hooks:", "- |", "  x", "- c"],          NO_KEY(5),     "loads")
("P5b",      ["hooks:", "- |", "   x", "- c"],         pass,          "loads")
("P7",       ["name: x\x0c"],                          pass,          "raises")
("P6-VT",    ["description: a\x0b  b"],                pass,          "raises")
("P6-FS",    ["description: a\x1c  b"],                pass,          "raises")
("P6-GS",    ["description: a\x1d  b"],                pass,          "raises")
("P6-RS",    ["description: a\x1e  b"],                pass,          "raises")
("P9-LS",    ['description: "a\u2028b"'],              UNCLOSED(2),   "loads")
("P9-PS",    ['description: "a\u2029b"'],              UNCLOSED(2),   "loads")
("P10-LS",   ["description: a\u2028  b"],              pass,          "loads")
("P10-PS",   ["description: a\u2029  b"],              pass,          "loads")
("P14",      ["description: x", '  "a"'],              pass,          "loads")
("P17",      ["hooks:", "- a", "  - b"],               pass,          "loads")
("P18",      ["description: x", "  - y: z"],           VALUE(3),      "raises")
("P22",      ["hooks:", "- @x"],                       pass,          "raises")
("H-2b",     ["description: a\x7fb"],                  pass,          "raises")
("H-3",      ["description: x", "  \x1f"],             pass,          "raises")
```
NO_KEY(n) etc. mean the module's constants `.format(n)`. 9 + 7 + 19 = 35 rows.

Step 2 (a) block AG (exact text, inserted after the kk2 entry, before the existing `# Item 119:` comment line):
```python
    # Item 126: probed agreements with PyYAML (ordinary ids, not kp/kf pins).
    "ag1_ff_split_to_col0": (_fm("description: a\x0cb", TOOLS), None, NO_KEY.format(3)),
    "ag2_nel_continuation": (_fm("description: a\x85  b", TOOLS), {"Read", "Write"}, None),
    "ag3_text_after_quote_quoted_parent": (_fm('description: "x"', '  "a" b', TOOLS), None, AFTER.format(3)),
    "ag4_dash_continuation": (_fm("description: x", "  - y", TOOLS), {"Read", "Write"}, None),
    "ag5_at_on_continuation": (_fm("description: x", "  @y", TOOLS), {"Read", "Write"}, None),
    "ag6_at_inside_value": (_fm("description: a@b", TOOLS), {"Read", "Write"}, None),
```
Step 2 (b) block PINS (exact text, after the kp4 entry):
```python
    "kf2_col0_item_after_plain": (_fm("hooks:", "- a", "  b", "- c", TOOLS), None, NO_KEY.format(5)),
    "kf3_nel_in_double_quote": (_fm('description: "a\x85b"', TOOLS), None, UNCLOSED.format(2)),
    "kf4_text_after_quote_on_cont": (_fm("description: x", '  "a" b', TOOLS), None, AFTER.format(3)),
    "kf5_text_after_flow_on_cont": (_fm("description: x", "  [a] b", TOOLS), None, FLOW_AFTER.format(3)),
    "kp5_c0_split_continuation": (_fm("description: a\x0c  b", TOOLS), {"Read", "Write"}, None),
    "kp6_c0_inline": (_fm("description: a\x01b", TOOLS), {"Read", "Write"}, None),
    "kp7_at_value": (_fm("description: @x", TOOLS), {"Read", "Write"}, None),
    "kp8_percent_value": (_fm("description: %x", TOOLS), {"Read", "Write"}, None),
    "kp9_grave_value": (_fm("description: `x`", TOOLS), {"Read", "Write"}, None),
```
(These are code strings, not the docstring, so `\x0c`, `\x85` and `\x01` are meant to be real characters. `\x0cb` is `\x0c` followed by `b`, because `\x` takes exactly two hex digits.)

Step 3 docstring edits (flattened text; I2 re-wraps):
- **A** (096 paragraph). Delete from "Also rejected (YAML's reading not checked):" to the paragraph end "...U+2028 or U+2029." (L46-L49), and put this in its place:
  "Checked against PyYAML for item 126 (versions in the Item 119 paragraph), where the test and every loader agree: a key with a tab before `#` and no value, then a column-0 item (`a`, tab, `#b:` / `- x`, nk16), and text that `str.splitlines()` splits at a form feed into a column-0 line with no key (`description: a`, form feed, `b`, ag1) are rejected; a plain value split at a next line character, U+0085, onto an indented continuation line (`description: a`, U+0085, `  b`, ag2) passes and loads. The shapes where they disagree are named in the Item 119 paragraph."
- **B** (104 paragraph). Delete from "Not checked (YAML's reading not checked):" to the paragraph end "...or the grave accent." (L63-L67), and put this in its place:
  "Checked against PyYAML for item 126, where the test and every loader agree: text after a closed quote on a continuation line under a quoted value (`description: "x"` / `  "a" b`, ag3) is rejected; a continuation that starts with `- ` outside `tools:`/`disallowedTools:` (`description: x` / `  - y`, ag4), and `@` inside a plain value or at the start of a continuation line (`description: a@b`, ag6; `description: x` / `  @y`, ag5) pass and load. Text after a closed quote or flow value on a continuation line under a plain value, and plain values starting with `@`, `%` or the grave accent, disagree; they are named in the Item 119 paragraph."
- **C** (Item 119 paragraph), three edits:
  - C1: "Measured on PyYAML 6.0.1 (SafeLoader) and 6.0.3 (SafeLoader and CSafeLoader), items 115 and 119." → "... items 115, 119 and 126." Only if step 1 printed exactly 6.0.1 (Safe) and 6.0.3 (Safe and CSafe). Otherwise stop (Missing inputs).
  - C2: directly after "`kp4_block_blank_wider`)" and before ". Known fail-closed", insert:
    "; text split by `str.splitlines()` at a form feed onto an indented continuation line (`description: a`, form feed, `  b`, `kp5_c0_split_continuation`); a C0 control character other than tab, LF and CR that `str.splitlines()` does not split at, inside a plain value (`description: a`, U+0001, `b`, `kp6_c0_inline`); a plain value starting with `@` (`description: @x`, `kp7_at_value`), `%` (`description: %x`, `kp8_percent_value`) or the grave accent (`kp9_grave_value`)"
  - C3: directly after "`kf1_block_item_one_col`)" and before ". That does not show", insert:
    "; a column-0 `- ` item right after an indented plain line under an earlier column-0 item (`hooks:` / `- a` / `  b` / `- c`, `kf2_col0_item_after_plain`); a double-quoted value holding a next line character, U+0085, which `str.splitlines()` splits at (`description: "a`, U+0085, `b"`, `kf3_nel_in_double_quote`); text after a closed quote or a closed flow value on a continuation line under a plain value (`description: x` / `  "a" b`, `kf4_text_after_quote_on_cont`; `description: x` / `  [a] b`, `kf5_text_after_flow_on_cont`)"
- Kept word for word: "That does not show that no other file PyYAML rejects passes." and every "This says nothing about what Claude Code does with such a file."

Step 4 code (Python 3.10; `re` is not needed):
```python
def test_no_unprobed_label():
    """Item 126: no "not checked" label is left in the module docstring; each probed shape is pinned (item 119) or stated as checked."""
    assert __doc__ is not None, "module docstring missing (run without -OO)"
    text = " ".join(__doc__.lower().split())
    assert "not checked" not in text, "a 'not checked' label is in the module docstring (item 126)"
```

Prevention guardrail (BUG; request L12, plus one new check):
- Every measured disagreement on this item's shapes is a kp/kf pin named in the Item 119 paragraph, so `test_known_disagreements_named` fails on drift either way or on a flipped pin (K1-K3).
- `test_no_unprobed_label` fails if any "not checked" label comes back, capitalised or wrapped (U1, U2). That is the request's root cause: a label written before any probe, with nothing re-checking it. This is test code in the test file, like 119's guard. No template or agent file changes, so no rule-text OK is needed. The PR description lists the new test.

Follow-up (for the person; not built here):
- R2 FOR 1: close the printable-character root in the parser. Reject any character outside PyYAML's printable set in the raw frontmatter, taken from `splitlines(keepends=True)`. This would turn kp5 and kp6 (and P7, VT/FS/GS/RS, H-2b, H-3) into agreements, and their ids would then be renamed. NEL, U+2028 and U+2029 must stay allowed. It needs its own item with I1/I3 mutant coverage.
- Moving the START check for `@`/`%`/grave after the continuation/block decision would close kp7-kp9. ag5/ag6 and `description: |` / `  @x` are its RI-012 negatives (R2 FOR 2).

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| PyYAML 6.0.1 pure run (step 1 (i)) | no 6.0.1 under `-I` | Stop: "6.0.1 not available". No docstring edit, because C1 names 6.0.1 |
| CSafeLoader in 6.0.1 (step 1 (i)) | `__with_libyaml__` False (expected, as in 119) | "not measured (CSafeLoader absent, 6.0.1)". The row's verdict rests on the 3 runs that exist |
| CSafeLoader in 6.0.3 (step 1 (ii)) | `__with_libyaml__` False | Stop, back to R3. C1 and "every loader" claim CSafe |
| A row's loader verdict (step 1) | no output, or a non-`yaml.YAMLError` exception | Stop, back to R3. Never assumed to be "raises" or "loads" |
| A row's test result (step 1) | differs from the PROBE list | Stop, back to R3 (the trace in Self-check is wrong) |
| Module `__doc__` (steps 3-4 guards) | python run with `-OO` | Both guards fail with "module docstring missing (run without -OO)". Never a pass |
| Base counts F0, S0 (steps 2, 4, 6) | other items share the branch | I2 takes them from its own runs before step 2. 03 gives only F0/S0-relative counts |
| Claude Code's YAML reader | not named anywhere | No runtime claim. The disclaimer stays |

## Self-check
R3 traced these by hand (no shell) on tests/test_agent_tools.py as read. `n = i + 2`; `_fm` line 1 is `---`. prev = (column, open), S = stack, K = kind, L = last_open. A column-0 `key:` or `key: v` first line opens S [0] with K map.

Rule text vs fixtures (item 121), for every new docstring clause:
- A1 tab-hash rejected: nk16 → NO_KEY(2). Holds.
- A2 form-feed split to a column-0 line with no key rejected: ag1 → NO_KEY(3). Holds.
- A3 NEL continuation passes: ag2 → pass. Holds.
- B1 text after quote under a quoted value rejected: ag3 → AFTER(3). Holds.
- B2 `- ` continuation passes: ag4 → pass. Holds.
- B3 `@` inside a value or at a continuation start passes: ag6, ag5 → pass. Holds.
- B4 / A4 "disagreements named in the Item 119 paragraph": kf4, kf5, kp7-kp9 (B4) and kf2, kf3, kp5, kp6 (A4) are all named in C2/C3. Holds (guard).
- Each C2/C3 clause: its own pin. kp5 pass, kp6 pass, kp7-kp9 pass; kf2 NO_KEY(5), kf3 UNCLOSED(2), kf4 AFTER(3), kf5 FLOW_AFTER(3). Holds.
- No clause is silent: no new clause states a shape without a fixture. The LS/PS, VT/FS/GS/RS, DEL, U+001F, P4, P5a/b, P14, P17, P18 and P22 rows are not stated in the docstring.

| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| 1. kf2 NO_KEY(5) | col-0 item needs prev_open (L363-L365); prev_open = line[0] ≠ " " and (item or open key) (L431) | `hooks:` S [0], prev (0, True), prev_open T. `- a` (n 3): item after open key ok; `_node` col 2, t `a`; lands 0, L[0] T → ok; levels [0, 2], K[2] None; prev (0, F) (dash, not op/sb/key); prev_open T. `  b` (n 4): 2 > 0 and prev not open → continuation, no colon, cont T; prev_open F. `- c` (n 5): item, prev_open F → NO_KEY, n = 3 + 2 = 5 | NO_KEY(5) |
| 2. kf3 UNCLOSED(2) | splitlines splits at \x85 (F7); `_quote_end` None → UNCLOSED (L349-L351) | front = [`description: "a`, `b"`, TOOLS]. Line i 0: VALUE_START_RE gives c `"` at s 13; scanning `a` reaches the end → None; n = 0 + 2 | UNCLOSED(2) |
| 3. kf4 AFTER(3), kf5 FLOW_AFTER(3) | L352-L353, L359-L360 run on every line before L381 | `  "a" b`: s 2, `_quote_end` 5, line[5:] ` b` not `( +#.*)? *` → AFTER, i 1 → n 3. `  [a] b`: `_flow_end` 6, line[6:] ` b` → FLOW_AFTER(3) | as pinned |
| 4. kp5 pass | split at \x0c gives `description: a` / `  b` | `description: a`: prev (0, F), cont T. `  b`: 2 > 0, prev not open → continuation; `_plain_colon('b')` F; cont T → no error. TOOLS: ind 0 → structure, lands 0, key; `_field` → Read, Write | pass |
| 5. kp6 pass | \x01 is not a splitlines break, not `\s`, not a tab | VALUE_START_RE c `a`; KEY_RE `description:`; `_node` t `a\x01b`: no `: ` → no error. TOOLS as row 4 | pass |
| 6. kp7-kp9 pass | START set is `&!*?:` (L346) | c = `@` / `%` / grave, none in the set; not a quote or flow; `_plain_colon` F | pass ×3 |
| 7. ag1 NO_KEY(3) | col-0 line must match KEY_RE (L366-L367) | split at \x0c gives line i 1 `b`: KEY_RE needs `:` → no match; n = 1 + 2 = 3 | NO_KEY(3) |
| 8. ag2 pass | split at \x85 | as row 4 (`description: a` / `  b`) | pass |
| 9. ag3 AFTER(3) | as row 3 | `description: "x"`: quote closes at 16, rest "" → ok; cut 16 → cont F. `  "a" b`: AFTER fires at L352 before NO_CONT (L384) → n 3 | AFTER(3) |
| 10. ag4, ag5, ag6 pass | continuation branch L381-L387; VALUE_START_RE c | ag4 `  - y`: c `y`; 2 > 0, prev (0, F) → continuation; `_plain_colon('- y')` F. ag5 `  @y`: c `@` not in START; continuation, no colon. ag6: c `a`, no `: ` | pass ×3 |
| 11. Info rows | same rules | P1: KEY_RE fails at tab+`#` → NO_KEY(2). P4: `  b: y` lands on 2 (K map), prev_open F → `- c` NO_KEY(5). P5a: `- \|` col 2, block 2; `  x` 2 > 2 F → block ends; prev_open F → NO_KEY(5). P5b: `   x` 3 > 2 → `continue` (prev_open stays T); `- c` ok, pops 2, lands 0 (L[0] T); TOOLS lands 0 → pass. P7: split gives a blank line, skipped → pass. VT/FS/GS/RS: as row 4. P9-LS/PS: as row 2. P10-LS/PS: as row 4. P14: `  "a"` closes, rest "" → continuation, no colon → pass. P17: prev (0, F) after `- a`; `  - b` continuation → pass. P18: `_plain_colon('- y: z')` T → VALUE(3). P22: `- @x` item after open key, no colon; TOOLS pops 2, lands 0 → pass. H-2b: \x7f as row 5 → pass. H-3: `  \x1f`: no VALUE_START match (\x1f is `\s`), lead `  ` has no tab, `t = ""` → skipped → pass | = PROBE list |
| 12. KNOWN_RE ids | `\bk[pf]\d+_\w+`, fullmatch on keys, findall on `__doc__` | New keys kf2-kf5, kp5-kp9 fullmatch (k, p/f, digit, `_`, word chars). `ag1_`...`ag6_`, `nk16` do not start with k[pf]\d. In texts A/B/C the only `k[pf]<digit>` tokens are the 9 backticked ids (nk16, ag1-ag6 do not match). Docstring set 5 + 9 = 14 = CASES set 5 + 9 = 14. kp5-kp9 expect ({Read, Write}, None); kf2-kf5 expect an error | guard passes |
| 13. "not checked" count | normalised lower-case `__doc__` | today: L46 "reading not checked", L63 "not checked", L64 "reading not checked" = 3. A deletes L46-L49's label, B deletes L63-L67's → 3 − 1 − 2 = 0. New texts contain "checked against", "does not split", "does not show", none of them "not checked" | 0 → guard passes |
| 14. Mutants | each edit breaks one guard condition; parser cases still pass | U1: "...file.\nNot checked.\n" → lower + join has "not checked" → fail (a guard without `.lower()` would miss it). U2: "not\nchecked." → join gives "not checked." → fail (a guard without the join would miss it). K1: named = 14 − {kp5} ≠ pinned → `['kp5_c0_split_continuation']`. K2: `ag7_` does not match KNOWN_RE; pinned lacks kf2, named has it → `['kf2_col0_item_after_plain']`; case ag7 passes. K3: kf6 is in both lists; it expects ({Read, Write}, None), tools not None → "kf entry expects a pass: kf6_at_value"; case kf6 passes. Uniqueness: `"""\nimport re` only at L129-L130; backticked ids only in the docstring; `"<id>": (` only in CASES | 5 of 5 killed, 1 failed each, F0 + 15 passed |
| 15. Counts | F0 + new tests | step 2: 6 + 9 = 15 cases → F0 + 15; step 4: + 1 → F0 + 16. Example: F0 = 206 (A1 at 01b9389) gives 206 + 16 = 222. Suite S0 + 16. Mutant rows U1, U2, K1, K2, K3 = 5 → `ROWS 5`. Probe rows 9 + 7 + 19 = 35 | as in steps 2, 4, 5, 6 |
| 16. Docstring safety | non-raw `"""` docstring (F6) | Texts A, B, C contain no backslash and no `"""` (the longest `"` run is one character: `"x"`, `"a" b`, `"a`, `b"`). Characters are named in words (form feed, U+0001, U+0085) | no hidden control characters, no early string end |

`check_handoff output (run by the orchestrator 2026-11-29 23:59 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 6
fact-check rows: 75
totals line: 75 rows -> 56 as-is, 15 fixed, 4 removed
PASS
```
