# 03 Research hand-off - 139
Status: READY
## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: CommonMark 0.31.2 §4.6 type 2 starts on a line that "begins with the string `<!--`" and ends at a line that "contains the string `-->`" | https://spec.commonmark.org/0.31.2/ (fetched 2026-11-30) | VERIFIED | - |
| 01 F2: the start line may have up to three spaces of indentation | https://spec.commonmark.org/0.31.2/ ("after up to three optional spaces of indentation") | VERIFIED | - |
| 01 F3: with no end line the block runs to "the last line of the document, or the last line of the container block"; an unclosed column-0 L6 opener hides L6 to EOF | https://spec.commonmark.org/0.31.2/ | VERIFIED | - |
| 01 F4: GFM "0.29-gfm (2019-04-06)" has the same type 2 start/end and run-to-end rule | https://github.github.com/gfm/ (fetched; page text ends near Example 270) | VERIFIED | - |
| 01 F5: which spec version github.com follows today (UNVERIFIED in 01) | none | UNSUPPORTED | Removed. The test docstring claims only "CommonMark 0.31.2 / GFM 0.29 block rule" |
| 01 F6: GFM inline HTML comment definition; comment-like text that does not match is shown literally (Examples 645, 646) | https://gfm.docschina.org/Inlines/Raw HTML.html (mirror; 645 `foo <!-- not a comment -- two hyphens -->` gives escaped text) | VERIFIED | - |
| 01 F7: CommonMark 0.31.2 §6.6 inline comment wording differs from GFM (UNVERIFIED in 01) | spec fetch has no §6.6 text | UNSUPPORTED | Removed. Nothing in the map uses inline-comment wording |
| 01 F8: "Code span backticks have higher precedence than any other inline constructs except HTML tags and autolinks" (GFM Example 354) | https://gfm.docschina.org/Inlines/Code spans.html | WRONG (example number) | Quote is right. It introduces Examples 351-352. The "same precedence, first to start wins" point is Examples 353-356 (353 is code, 354 is a tag). The block rule does not depend on it: a line that starts with a backtick is not a type 2 start (F1) |
| 01 F9: `_md_lines` follows CommonMark §4.5 fences, check_pipeline.py L739-763, `FENCE_OPEN` | scripts/check_pipeline.py L739 (comment), L740 `FENCE_OPEN`, L743-763 `_md_lines` | VERIFIED | - |
| 01 F10: `re.S` makes `.` match newline; `*?` matches "as few characters as possible"; `finditer` yields non-overlapping matches left to right | https://docs.python.org/3/library/re.html | VERIFIED | - |
| 01 F11: `_md_lines` drops comments with `re.sub(r"<!--.*?-->", "", text, flags=re.S)` at L750, which removes the newlines inside a multi-line comment, so its rows are not file line numbers | scripts/check_pipeline.py L750 | VERIFIED | - |
| 01 F12: check_pipeline.py L357-360 lists the known gap: comments dropped before fences are tracked | scripts/check_pipeline.py L357-360 | VERIFIED | - |
| 01 F13: `_read` L670-686 is the single reader (strict UTF-8, newline-normalised); tests enumerate agents with `sorted((REPO / ".claude" / "agents").glob("*.md"))` and assert non-empty, test_agent_tools.py L946-947 | scripts/check_pipeline.py L670-686; tests/test_agent_tools.py L946-947 | VERIFIED | - |
| 01 F14: pyproject requires Python ">=3.10"; dependencies are numpy and pandas only | pyproject.toml L9-10 (pytest is an optional dev extra) | VERIFIED | - |
| 01 F15: 18 files in scope (1 + 8 templates + 7 agents + 2 commands); .claude has only agents/ and commands/ | Glob `templates/*`, `.claude/**/*` (R3, 2026-11-30) | VERIFIED | - |
| 01 F16: .claude has 0 `<!--` and 0 `-->`; ripgrep skips hidden dirs under a root search | Grep path .claude (R3): 1 match for `Fact Checker`, 0 for `<!`, `-->` and fences | WRONG (second half) | First half VERIFIED. The Grep tool used here found `.claude/agents/r3-fact-checker.md` from a repo-root search, so "a root search skips .claude" does not hold for this tool. What stays: the test uses explicit paths under `.claude` |
| 01 F17: templates have 10 `<!--` openers, 9 closed on the same line, daily-audit L3 opens and L6 closes, all at column 0 | Grep -o `<!--` and `-->` over templates/ (one of each per line; same 10 lines apart from L3 and L6); Read daily-audit.md, verification.md, build-report.md | VERIFIED | - |
| 01 F18: recurring-issues L6 is closed by L13; "two more" literal strings, L187 and L188, both in code spans | Grep `<!--` or `-->` over logs/recurring-issues.md: L6, L13, L187, L188, L191 | WRONG (count) | Three more lines, not two: L187 (`-->`), L188 (`<!--` and `-->`), L191 (`-->` inside the backticked grep command). All in backticks, none at line start. Totals in scope: 12 literal `<!--`, 14 literal `-->` |
| 01 F19: 18 lines match `^## RI-`, 17 match `^## RI-\d{3}:`; L7 is the template heading inside the comment | Grep count on logs/recurring-issues.md: 18 and 17 | VERIFIED | - |
| 01 F20: 8c9d8b3 evidence (`grep -c -- '-->'` = 0, closer removed in 5b11308) | request.md L9; logs/audit/2026-11-30.md L113-114 (A1's measurement) | VERIFIED | Repo record only (R3 has no git). The map has I2 re-measure it on the stored fixture before writing the test (step 1 gate) |
| 01 L5: RI-017 at L185-191, RI-008 L111-116, RI-012 L149-152; audit 077 L81-82 known gap | logs/recurring-issues.md; logs/audit/2026-11-19-077.md L81-82 | VERIFIED | - |
| 01 Numbers: 1+8+7+2 = 18 files; 10+1+0 = 11 line-start openers, +1 code-span = 12 `<!--`; 18-1 = 17 headings; line = newlines before match + 1 (5+1 = 6) | Self-check rows 1-5 | VERIFIED | - |
| 02: RI-017's literal guardrail wording "fails at head in two places" (L188 code-span `<!--` and L7 heading) | logs/recurring-issues.md L188, L7 | WRONG | One place. L188's `<!--` is closed by `-->` on the same line, so the literal "every `<!--` ... matching `-->` before the next `<!--`" passes at head (01 F18 says the same). Only the heading clause fails (L7). An unclosed code-span `<!--` is the latent false failure; a fixture pins it (step 6) |
| 02: A1 scanned 148 work/*/05 and 06 files, 0 lines open `<!--` with no `-->` after it on the same line | logs/audit/2026-11-19-077.md L81-82 | VERIFIED | - |
| 02: RI-012 fixes sent back for missing negative text-match tests: 084, 082, 099 | logs/recurring-issues.md L150 | WRONG | I3 sent back 084 and 082. 099 was a near miss (check_handoff tests checked presence only) that became an item, not a send-back |
| 02: whether test_read_census covers tests/ (UNVERIFIED in 02) | tests/test_pipeline_check.py L4141-4163 | UNSUPPORTED (open in 02; now measured) | The census parses only scripts/check_pipeline.py (`ast.parse` of that one file, exactly 2 reads). A reader in tests/ does not touch it. A new read call in check_pipeline.py would break it, so the scanner goes in tests/ and reads through `_read` |
| 02: precedent: 131 did the full language search; 132-136 were N/A | logs/research/2026-11-30.md L7-16 | VERIFIED | - |
| 02 FOR 1: the closer test is "this line (opener line included) contains `-->`", so `<!-->` and `<!--->` close on their own line | https://spec.commonmark.org/0.31.2/ ("If the first line meets both the start condition and the end condition, the block will contain just that line") | VERIFIED | - |
| 02 FOR 1: inside an open comment, a fence line is comment text | https://spec.commonmark.org/0.31.2/ (type 2 ends only at a line containing `-->`) | VERIFIED | - |
| 02 FOR 1: report `file:line` "from a line counter on `_read(path).splitlines()`" | check_pipeline.py L670-686 (`_read` returns `(text, why)`); https://mail.python.org/pipermail/python-checkins/2015-April/135329.html (splitlines boundary table); https://spec.commonmark.org/0.31.2/ §2.1 (line ending = LF, CR, CRLF) | WRONG | `_read` returns a tuple. `str.splitlines` also splits on VT, FF, U+001C-U+001E, U+0085, U+2028 and U+2029, while a CommonMark line ends only at LF, CR or CRLF. Fix: `text, why = _read(path)`, `assert why is None`, lines = `text.split("\n")` (trailing empty element dropped). 0 such characters in the 18 files today (Grep), so a fixture pins it |
| 02 FOR 2: 0 files at head have a nested opener | Grep -o `<!--` per line (templates, recurring-issues); daily-audit L4-L5 have none | VERIFIED | - |
| 02 FOR 3: a fixture made by deleting the first `-->` line from today's file "is the 8c9d8b3 shape" | request.md L9 names the 8c9d8b3 copy; its content was not read (no git) | UNSUPPORTED | Fixed: the main fixture is the real bytes of `git show 8c9d8b3:logs/recurring-issues.md`, stored in tests/ (I2 runs git, step 1). The synthetic deletion stays as a second case and is called synthetic |
| 02 FOR 3: pins: each glob non-empty; 18 files; 17 visible `^## RI-\d{3}:` headings, L7 hidden; pin as `>=` so new RIs need no edit | Glob and Grep counts above | VERIFIED | Pins set per glob in step 3 |
| 02 AGAINST 1: GitLab issue 409: "the characters comprising an HTML comment get encoded before being sent to output", so there comments show as text | https://gitlab.com/gitlab-org/gitlab-foss/issues/409 (quote and title "Markdown Incorrectly Renders HTML Comments" found; no date or state shown) | WRONG (tense) | Quote VERIFIED. It is a past bug report, not evidence of how GitLab behaves today. The docstring keeps "GFM/CommonMark block rule" only |
| 02 AGAINST 1: "The Bitbucket issues in the search point the same way" | no URL given | UNSUPPORTED | Removed |
| 02 AGAINST 2: "HTML blocks are treated like any other block level element, including that they will interrupt lists" | https://talk.commonmark.org/t/html-comment-tags-break-markdown-list-indentation/4459 (user vas) | VERIFIED | - |
| 02 AGAINST 2: a line indented 4+ spaces is not a comment start | https://spec.commonmark.org/0.31.2/ (start condition only after up to three spaces) | VERIFIED | - |
| 02 AGAINST 3: `_md_lines` is a second markdown reader with a different, comment-first rule | check_pipeline.py L743-763 | VERIFIED | Follow-up, not widened (step 9) |
| Lang zh-CN: "注释不能嵌套。换句话说，`<!--` 之后的第一个 `-->` 会关闭注释。" = "Comments cannot be nested. In other words, the first `-->` after `<!--` closes the comment." | https://developer.mozilla.org/zh-CN/docs/Web/HTML/Guides/Comments | VERIFIED | Translation checked against the original |
| Lang ja: no nesting, first `-->` closes; "このテキストは文字列 `>` または `->` で始めることはできません。" | https://developer.mozilla.org/ja/docs/Web/HTML/Guides/Comments | VERIFIED | Translation checked |
| Lang es: "Todo lo que va desde `<!--` hasta el final del archivo desaparece..." ; "el comentario exterior termina antes de tiempo..." | https://coddy.tech/docs/es/html/comments | VERIFIED | Translation checked. Advice for HTML files, not markdown; one source with fr/pt |
| Lang fr: "Tout ce qui suit `<!--` jusqu'à la fin du fichier disparaît..." ; "le commentaire extérieur se termine trop tôt et la suite déborde sur la page." | https://coddy.tech/docs/fr/html/comments | VERIFIED | Translation checked |
| Lang pt: "Você pode dizer GitHub para ocultar o conteúdo do Markdown renderizado colocando o conteúdo em um comentário HTML." | https://docs.github.com/pt/enterprise-server@3.17/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax | VERIFIED | Translation checked |
| Lang pt: "Tudo depois de `<!--` até o fim do arquivo some..." | https://coddy.tech/docs/pt/html/comments | VERIFIED | Translation checked |
| Lang it: "si racchiude il testo tra `<!--` e `-->`" ; "Possiamo racchiudere in un commento anche molte righe"; nothing on unclosed or nested | https://www.html.it/pag/16031/commenti-in-html/ | VERIFIED | Translation checked |
| 02: languages already used on 2026-11-30: Russian, Dutch, Arabic (131), Hindi (138), German and Korean (137) | logs/research/2026-11-30.md L16-18 | VERIFIED | - |
| 02 hole 7: an explicit `Path(".claude/agents").glob("*.md")` reads the hidden dir | tests/test_agent_tools.py L946-947 uses exactly this with a non-empty assert | VERIFIED | - |
**Totals:** 47 rows checked → **35 VERIFIED as-is**, **9 fixed**, **3 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)
## Removed claims
1. 01 F5: which spec version github.com uses (no source; nothing depends on it).
2. 01 F7: CommonMark 0.31.2 §6.6 inline comment wording (never fetched; not used).
3. 02 AGAINST 1: "Bitbucket issues point the same way" (no URL).
## Implementation map
Decisions on the 01 open questions:
1. Opener: the renderer-faithful rule (a). A line with 0-3 spaces then `<!--`, outside a fence and outside a comment, opens a comment. A mid-line `<!--` is a not-checked form, because GFM shows an unclosed one as text (F6).
2. Nesting: the strict rule stays, because the request asks for "closed before the next `<!--`". Inside an open comment, any `<!--` before the closer is NESTED, because comment text is raw.
3. Containers: `- <!--` and `> <!--` are not counted. A 1-3 space opener under a list item is counted to EOF (fails closed). Both are documented and pinned.
4. Heading pattern: `^## RI-\d{3}:`.
5. Fixture: the real 8c9d8b3 copy, stored, plus the synthetic deletion.
6. Scope: work/ and logs/audit/ stay out. Step 9 makes them a follow-up item.

| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 1 | Fixture: I2 runs `git show 8c9d8b3:logs/recurring-issues.md > tests/md_comment_fixture_8c9d8b3_recurring_issues.md` (exact bytes; precedent tests/conjuncts_fixture_122_05.md). The test never runs git (RI-014, clone depth) | git object 8c9d8b3 | new fixture file | Gate, pasted in 05: `sha256sum` and `wc -l` of the fixture; `grep -c -- '-->'` = 0; `grep -n -- '<!--'` shows its first line-start `<!--` at L6. If either check differs, stop and send 03 back to R3 | Not a filter. R3 could not run git; A1's record says 0 `-->` (audit 2026-11-30 L114). I2 measures it |
| 2 | Scanner in new `tests/test_md_comments.py`: `comment_scan(text) -> (problems, comment_lines, openers)`. Lines = `text.split("\n")`, final empty element dropped. State machine: (i) Outside a comment, track fences with `check_pipeline.FENCE_OPEN` plus the `_md_lines` closer rule (an unclosed fence runs to EOF) and skip fenced lines. (ii) Outside a fence and a comment, `re.match(r" {0,3}<!--", line)` opens a comment at column p. (iii) The closer is the first `-->` at index >= p+2 on that line, else the first later line that contains `-->`; fences are ignored inside a comment. (iv) A `<!--` after p+4 and before the closer gives NESTED at its line. (v) After a closer, the rest of that line is scanned for `<!--`, which opens a comment the same way. (vi) No closer gives UNCLOSED, message `"<name>:<n> <!-- never closed; hides L<n>-L<end>"`. comment_lines = opener line through closer line, inclusive. Docstring: "CommonMark 0.31.2 §4.6 / GFM 0.29 type 2 block rule", the sources, and the not-checked forms. Stdlib `re` only; Python 3.10 syntax | text from `_read` | problem list `[(line, kind, end)]`, comment line set, opener count | Step 6 fixtures; mutants M1-M12 (step 7) | Rule applies to 18 of 18 files. 0 fenced lines skipped at head (Grep: 0 ``` or ~~~ in templates, .claude and recurring-issues) |
| 3 | `test_repo_markdown_comments_closed`: scan logs/recurring-issues.md, `templates/*.md` and `(REPO/".claude").rglob("*.md")`, each read with `text, why = check_pipeline._read(p)` and `assert why is None` (path named). Pins: templates >= 8, .claude/agents >= 7, .claude/commands >= 2, recurring-issues present, total openers >= 11. Assert 0 problems, listing every message | 18 files at head | pass/fail with `file:line` messages | Passes at head with 0 problems and 11 openers. Each pin fails when its glob is emptied; M12 is killed | 11 of 11 line-start openers closed (9 same-line, 2 multi-line: daily-audit L3-L6, RI L6-L13); 0 nested; 0 reopened; 18 files; branch head 2026-11-30; Grep `<!--` and `-->` with -o (R3) |
| 4 | `test_ri_headings_visible`: every `^## RI-\d{3}:` line of logs/recurring-issues.md is outside comment_lines; count >= 17; the line `## RI-<NNN>: <short name>` is inside comment_lines | recurring-issues.md | pass/fail naming hidden heading lines | Head: 17 visible, template line hidden. Fixture F-hidden-heading fails | 17 of 17 `^## RI-\d{3}:` visible; 18 `^## RI-` minus 1 template = 17 (Grep count, 2026-11-30) |
| 5 | `test_8c9d8b3_copy_fails_at_line_6` (stored fixture, display name `logs/recurring-issues.md@8c9d8b3`): problems[0] == (6, "UNCLOSED", fixture line count); its message starts with `logs/recurring-issues.md@8c9d8b3:6 `; the heading check reports > 0 hidden RI headings. `test_closer_dropped_from_head_copy_fails_at_line_6`: the head text with its first line equal to `-->` removed gives problems[0] at line 6, UNCLOSED | step 1 fixture; head file | two assertions on the failing shape, both passing | Request "Done": fails naming the file and line 6 | Synthetic: L13 `-->` removed, the opener stays at L6 (5 newlines before it). Real copy: step 1 gate |
| 6 | Named fixture tests (each string is in Self-check): unclosed + span; 3-space opener counts; 4-space and tab are not openers; `<!-->` and `<!--->` close on their line; the code-span lines `` x `<!--` y `` and `` `<!--` here `` are not openers (RI-012 negative); a `<!--` inside a backtick fence, a tilde fence or an unclosed fence is skipped; a fence inside a comment is text; nested (line and inline); reopen after a closer; LF-only line numbers (form feed; multi-line comment before an unclosed opener); not-checked forms pinned as today's behaviour (mid-line `see <!-- x`, `- <!-- x`, `> <!-- x`, stray `-->`: 0 problems each); F-hidden-heading | literal strings | pytest results | Each expected value in Self-check holds | Fixtures only; each fixture has 1 known outcome (Self-check) |
| 7 | Mutants via `python3 scripts/mutants.py` at the build sha (RI-015/016; `Mutant base:` and `Mutant rows:` fields): M1 UNCLOSED never reported; M2 no fence tracking; M3 closer searched from p+4; M4 indent `\s*`; M5 opener matched anywhere (`re.search`); M6 nested check dropped; M7 heading pattern `^## RI-`; M8 fences tracked inside a comment; M9 rest of the closer line not scanned; M10 `splitlines()`; M11 heading check always "visible"; M12 opener regex never matches | build sha | mutant table | Each KILLED by the named test: M1 unclosed, 8c9d8b3, synthetic; M2 fenced-skip; M3 short comments; M4 four-space-and-tab; M5 code-span; M6 nested; M7 test_ri_headings_visible (L7 shows as hidden); M8 fence-in-comment; M9 reopen; M10 LF-only; M11 hidden-heading and 8c9d8b3; M12 repo opener pin >= 11 | 12 rows planned |
| 8 | Full suite plus `python3.11 -m py_compile tests/test_md_comments.py` (RI-008) | branch | Suite line in 05 | 0 failed; compile OK | - |
| 9 | 05 Deviations: name the scope gap (work/*/*.md, logs/audit/*.md, `_md_lines` comment-before-fence order, check_pipeline L357-360) for A1 to open as a follow-up item. Do not widen 139 | - | note in 05 | A1 reads it | - |

<!-- Required for every filter or window rule (universe/price/asset cap, liquidity, DTE, delta, weekday): "<n pass> of <n checked>, <date range>, <command or test>". 0 or blank → Status BLOCKED. Other steps: "–". -->

Prevention guardrail (BUG, step 3): this is the request's guardrail, as proposed by A1, made to follow the renderer's rule. RI-017 moves to GUARDED when 139 is merged and M1 is killed on main.

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| A scoped file's text (`_read`, steps 3-4) | unreadable or not UTF-8 | Test fails: `<path> unreadable (<detail>)`. Never skipped, never read as "no comments" |
| A scoped glob (step 3) | empty | Test fails: `no files under <dir>` (per-dir pin) |
| 8c9d8b3 fixture (step 5) | missing file | Test fails: `fixture missing: <path>`. Never `pytest.skip` |
| Ticker screen inputs (`screen.TESTS`, `MISSING_POLICY`) | n/a | n/a: this item has no ticker screen and no trade (01 Question) |

<!-- Every optional input a step reads. Absent never means none, 0, a default or a pass. -->
## Self-check
Re-derive every numeric threshold in the map from that step's "How we check it" formula, and run every worked example against the trigger of the rule it shows. Show the arithmetic.
Rule text vs fixtures: for each clause of a rule text (template line, docstring, usage line), list every fixture outcome it speaks about and mark it holds, fails or silent; a clause that fails is fixed before READY, and a clause no fixture speaks about gets one (item 121).
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| Files in scope (step 3 pins) | 1 + templates + agents + commands | 1 + 8 + 7 + 2 = 18; pins 8, 7, 2 equal today's counts | holds |
| Opener pin >= 11 (step 3) | templates + RI + .claude line-start openers | 10 + 1 + 0 = 11; same-line 9 + multi-line 2 = 11 | holds |
| Literal strings (F18 fix) | `<!--`: 10 + L6 + L188; `-->`: 10 + L13 + L187 + L188 + L191 | 12; 14 | holds |
| Heading pin >= 17 (step 4) | `^## RI-` count - template line | 18 - 1 = 17 = the `^## RI-\d{3}:` count of 17 | holds |
| Line number (steps 2, 5) | newlines before match + 1 | RI L6: 5 + 1 = 6. Fixture `"a\nb\n<!-- x\nc\n"`: `<!--` at offset 4 with 2 newlines before it, so L3; split gives 5 elements, the last (empty) is dropped, 4 lines: UNCLOSED (3, end 4), "hides L3-L4" | holds |
| Closer index >= p+2 (step 2) | `line.find("-->", p+2)` | `<!-->`: index 2 = 0+2, closed. `<!--->`: index 2 reads `---`, index 3 reads `-->`, closed. M3 `find("-->", 4)`: `>` and `->` hold none, so UNCLOSED (fixture has no later `-->`) | holds |
| Indent (step 2) | `re.match(" {0,3}<!--")` | `"   <!-- x"` (3 spaces) matches: UNCLOSED L1. `"    <!-- x"` (4) and `"\t<!-- x"` do not: 0 problems | holds |
| Nested (step 2) | a `<!--` in (p+4, closer) | `"<!-- a <!-- b -->"`: second `<!--` at 7, closer at 14, 7 < 14: NESTED L1. `"<!-- a\n<!-- b\n-->\nc\n"`: NESTED L2 | holds |
| Reopen (step 2) | rest of the closer line | `"<!-- a -->x<!-- b\nc\n"`: closer at 7-9, `<!--` at 11, `find("-->", 13)` = -1 on both lines: UNCLOSED L1, hides L1-L2. `"<!-- a --> <!-- b -->"`: 0 problems | holds |
| Fences (step 2) | skipped outside a comment, text inside | `"```\n<!-- x\n```\nok\n"` and its `~~~` twin: 0 problems (M2 gives UNCLOSED L2). `"```\n<!-- x\n"`: 0. `"<!--\n```\n-->\nok\n"`: 0 (M8 gives UNCLOSED L1) | holds |
| LF-only lines (step 2) | `split("\n")` | `"a\x0cb\n<!--\n"`: L2 (splitlines would say L3, M10). `"<!-- a\nb\n-->\nc\n<!-- d\n"`: UNCLOSED L5 (an `_md_lines`-style removal would say L2) | holds |
| Code span (RI-012) | line-start only | `` "x `<!--` y\n" `` and `` "`<!--` here\n" ``: 0 problems (M5 gives UNCLOSED L1) | holds |
| Clause c1 "0-3 spaces then `<!--`, outside fence and comment, opens" | fixtures: unclosed and 3-space (reported); 4-space, tab, code-span, fenced (not reported) | as above | holds |
| Clause c2 "closed by the first `-->` at or after p+2, own line included" | `<!-->`, `<!--->`, daily-audit L3-L6 shape, head | as above | holds |
| Clause c3 "no closer: UNCLOSED at the opener, hides L<n>-L<end>" | unclosed fixture, 8c9d8b3, synthetic | as above; the real copy's end = its line count (step 1 gate) | holds |
| Clause c4 "a `<!--` before the closer: NESTED at its line" | nested, line and inline | as above | holds |
| Clause c5 "the rest of a closer line is scanned again" | reopen, re-closed | as above | holds |
| Clause c6 "inside a comment, fence lines are text" | fence-in-comment | as above | holds |
| Clause c7 "outside a comment, fenced lines are skipped; an unclosed fence runs to EOF" | backtick, tilde, unclosed fence | as above (CommonMark §4.5: the code block runs to the end of the document) | holds |
| Clause c8 "line numbers count LF only" | form feed; multi-line comment before | as above | holds |
| Clause c9 "not checked: mid-line `<!--`, `- <!--`, `> <!--`, stray `-->`" | not-checked fixtures, 0 problems each | 0 such lines in the 18 files (Grep: all 11 openers at column 0, no container forms, no other line-start HTML) | holds (pinned as today's behaviour) |
| Clause c10 "every `## RI-NNN:` heading is outside comment_lines" | head: 17 visible; F-hidden-heading (`"<!--\n## RI-001: x\n"` fails); 8c9d8b3: > 0 hidden | as above | holds |
## Recurring issues checked
I read logs/recurring-issues.md first. Open or ESCALATED entries checked:
- RI-001 (ESCALATED): every rule in the map has a count in Feasibility, and no rule says "always".
- RI-014 (OPEN): the test runs no git, and the 8c9d8b3 copy is stored bytes, so the result does not depend on clone depth.
- RI-016 (OPEN): step 7 runs mutants only through scripts/mutants.py, with the BASE row and the template fields.
- RI-017 (OPEN): this item. Its GUARDED condition is in the note under step 3.

Also applied:
- RI-002: an unreadable file, an empty glob or a missing fixture fails the test and never passes it.
- RI-004 and RI-005: the worked examples are checked in Self-check.
- RI-006: totals come from check_handoff.
- RI-008: Python 3.10 syntax and stdlib only (step 8).
- RI-012: code-span negative fixtures and mutant M5.
- RI-015: mutants run with the mutants.py environment.

This file has only the template's two comments. Both start at column 0 and close on the same line.
`check_handoff output (run by the orchestrator 2026-11-30 23:50 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 5
fact-check rows: 47
totals line: 47 rows -> 35 as-is, 9 fixed, 3 removed
PASS
```
