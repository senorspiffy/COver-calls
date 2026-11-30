# 01 Research brief - 139
## Question
How should a test in tests/ detect an unclosed HTML comment (`<!--` with no `-->`) in logs/recurring-issues.md, templates/*.md, .claude/agents/*.md and .claude/commands/*.md, and check that every `## RI-` heading in recurring-issues.md is outside a comment? It must pass at the branch head and fail on the 8c9d8b3 copy of recurring-issues.md, naming the file and line 6 (request.md "Done looks like"). This item is about tooling for the rule and log files. It involves no ticker screen and no trade.

Recurring issues read first: RI-017 (this item, OPEN, 1 occurrence) is logs/recurring-issues.md L185-191. RI-008 (Python >= 3.10, L111-116) and RI-012 (substring guessing, L149-152) also apply to the build. In logs/ the only earlier mention of a `<!--` problem is logs/audit/2026-11-19-077.md L81-82: the known gap "an unclosed `<!--` in a fence", and on that day 0 lines in work/*/05 and 06 had an unclosed opener on the same line.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
How renderers treat `<!--` (this is why the person saw an empty page):
1. In CommonMark 0.31.2 §4.6, HTML block type 2 starts on a "line [that] begins with the string `<!--`". It ends at a "line [that] contains the string `-->`". [https://spec.commonmark.org/0.31.2/]
2. The start line may have up to three spaces of indentation, not four. [https://spec.commonmark.org/0.31.2/]
3. If no line meets the end condition, the HTML block runs to "the last line of the document, or the last line of the container block containing the current HTML block". With an unclosed L6 opener at column 0 in no container, everything from L6 to the end of the file is one raw HTML comment. That is how the content became invisible. [https://spec.commonmark.org/0.31.2/]
4. GitHub Flavored Markdown (spec "Version 0.29-gfm (2019-04-06)") has the same type 2 start and end conditions and the same run-to-end-of-document rule. [https://github.github.com/gfm/]
5. Which exact spec version github.com's renderer follows today: UNVERIFIED. Findings 1-4 agree across both specs, so the block-level behaviour does not depend on the answer.
6. Inline raw HTML (GFM 0.29 Raw HTML section): an HTML comment is "`<!--` + text + `-->`" with restrictions on the text. Comment-like text that does not match the definition is shown as literal text (Examples 645, 646). So a `<!--` in the middle of a line that is never closed shows up as visible text. It hides nothing. Only a line-start `<!--` (finding 1) hides the rest of the file. [https://gfm.docschina.org/Inlines/Raw HTML.html] (a mirror of the GFM spec; the upstream page fetch was cut off before §6, so the wording was checked on the mirror only)
7. The CommonMark 0.31.2 inline "HTML comment" definition (§6.6) differs from GFM 0.29's. The exact 0.31.2 wording is UNVERIFIED (the fetched spec page ended before §6). This does not change the block-level rule in finding 1.
8. "Code span backticks have higher precedence than any other inline constructs except HTML tags and autolinks." (GFM Example 354). Whichever construct starts first wins, so a `<!--` written inside backticks that open earlier is code-span text, not a comment. A line that starts with a backtick is not a type 2 HTML block start (finding 1). [https://gfm.docschina.org/Inlines/Code spans.html] (mirror of GFM spec)
9. Inside a fenced code block, `<!--` is literal code. The repo already follows CommonMark §4.5 fences in `scripts/check_pipeline.py::_md_lines` (L739-763, `FENCE_OPEN`). (repo file; spec section cited in its docstring)

Python behaviour the checker will rely on:
10. `re.DOTALL`/`re.S` makes `.` match a newline. Non-greedy `*?` matches "as few characters as possible". `re.finditer` yields non-overlapping matches from left to right. [https://docs.python.org/3/library/re.html]
11. `_md_lines` drops comments with `re.sub(r"<!--.*?-->", "", text, flags=re.S)` (check_pipeline.py L750). An unclosed `<!--` does not match, so it stays in the text. The removal also deletes the newlines inside a multi-line comment, so line numbers in `_md_lines` rows no longer equal file line numbers. If the new test reuses `_md_lines`, it cannot report "line 6" directly. It has to work from the original text offsets (e.g. `text.count("\n", 0, m.start()) + 1`). (repo file; regex behaviour per finding 10)
12. check_pipeline.py L357-360 already lists the known gap "comments are dropped before fences are tracked, so a `<!--` inside a fence with no `-->` on its line hides text to the next `-->`". The new test should not inherit this order: it should track fences first. (repo file)
13. `_read(path)` (check_pipeline.py L670-686) is the project's single reader (strict UTF-8, newline-normalised, RI-014). Existing tests enumerate agent files with `sorted((REPO / ".claude" / "agents").glob("*.md"))` and assert the list is not empty (tests/test_agent_tools.py L946-947). (repo files)
14. pyproject.toml requires Python ">=3.10", and the only dependencies are numpy and pandas. A markdown parser library is not a dependency, so the check should use stdlib `re`, which also keeps RI-008 in mind. (repo file)

Measured today on this checkout (Read/Grep only, no shell, no git):
15. The 18 files in scope are recurring-issues.md, 8 templates (build-plan, build-report, daily-audit, improvement-review, request, research-brief, research-handoff, verification), 7 agents (a1, i1, i2, i3, r1, r2, r3) and 2 commands (daily-audit, run-item). .claude/ has no subdirectory beyond agents/ and commands/, so RI-017's `.claude/**/*.md` and the request's two globs name the same files today. (Glob)
16. .claude/ has 0 `<!--` and 0 `-->`. Note that ripgrep skips hidden dirs under a root search, so .claude has to be searched by its own path. The test's glob must also not skip `.claude` (pathlib glob of an explicit path does not). (Grep)
17. templates/ has 10 `<!--` openers. 9 are closed on the same line: build-report L17, daily-audit L18, request L2/L5/L6, research-handoff L12/L16, verification L4/L15. 1 is multi-line: daily-audit L3 opens and L6 closes. All 10 are at column 0. (Grep, Read)
18. logs/recurring-issues.md at head: L6 `<!-- Entry format:` is closed by L13 `-->` (A1's 2026-11-30 fix is present). There are two more literal `<!--`/`-->` strings, both inside backtick code spans: L187 (`-->` only) and L188 (`<!--` then `-->`). A naive "any `<!--` string" scan treats L188 as opened and closed on the same line, so it passes by luck. A prose line that quotes only `` `<!--` `` would be a false failure unless code spans are excluded or only line-start openers are counted. (Grep, Read)
19. recurring-issues.md has 18 lines matching `^## RI-`: 17 real entries (RI-001 to RI-017) plus L7 `## RI-<NNN>: <short name>`, which is inside the entry-format comment on purpose. A test that requires "every `## RI-` heading outside a comment" fails on the fixed head file unless the heading pattern is `^## RI-\d{3}:`, or the template line is excluded by name. (Grep)
20. The 8c9d8b3 evidence (`grep -c -- '-->'` = 0; closer removed in 5b11308) comes from request.md L9 and logs/audit/2026-11-30.md L113-114. I ran no git command, so whether that copy has any other `<!--` after L6 is UNVERIFIED. Either way, a rule of "closed before the next `<!--` or end of file" names L6 first.

## Numbers used (show the math)
- Files in scope: 1 + 8 + 7 + 2 = 18 (finding 15).
- Openers in scope at head: 10 (templates) + 1 (recurring-issues L6) + 0 (.claude) = 11 line-start openers, all closed. There is also 1 code-span `<!--` (recurring-issues L188), giving 12 literal `<!--` strings.
- `## RI-` lines: 18 total - 1 template line (L7) = 17 real headings, which matches RI-001..RI-017.
- Line number from an offset: line = number of "\n" before the match start + 1. For L6, 5 newlines come before it (L1-L5), so 5 + 1 = 6.

## Fit for a ~$3k account
No effect on trading, capital, assignment, dividends, taxes or liquidity. This is a guardrail on the rule and log files. It keeps the person able to read logs/recurring-issues.md on GitHub, which is where ESCALATED issues are reported (RI file L3-4). No brokerage involved.

## Open questions
1. Opener definition, for R2/R3/I1 to choose:
   - (a) Renderer-faithful: only a line starting with 0-3 spaces then `<!--`, outside fences, counts (findings 1, 2, 6, 8). An unclosed inline `<!--` hides nothing.
   - (b) Stricter: any `<!--` outside fences and code spans.
   - The request's wording "each `<!--`" reads like (b). (a) matches the harm. Both pass at head and fail at 8c9d8b3 L6. (b) needs a code-span rule, which is the RI-012 substring risk. In either case, a mutant that drops the code-span or fence handling should be killed.
2. The request's "closed before the next `<!--`" is stricter than the renderer: a `<!--` inside an open comment is just comment text, and the comment ends at the first `-->` (finding 1). Is the strict rule wanted? 0 files at head have a nested opener (finding 17-18), so either rule passes today.
3. Container blocks: `- <!-- x` or `> <!-- x` starts an HTML block inside a list item or blockquote, and that block ends with the container (finding 3). Should the test treat `<!--` after list or quote markers as an opener? Today none of the 18 files has one (all 11 openers are at column 0).
4. The heading check pattern: `^## RI-\d{3}:` (excludes the L7 template line, finding 19) vs `^## RI-` with L7 named as an exception.
5. The 8c9d8b3 fixture: a copy saved from `git show 8c9d8b3:logs/recurring-issues.md` into tests/ (exact bytes; the I team runs git) vs a short synthetic fixture with an unclosed opener at line 6. The request's "Done" names the 8c9d8b3 copy.
6. Should the scope also cover other shared markdown that the person reads (work/*/*.md, logs/audit/*.md)? 077's scan (logs/audit/2026-11-19-077.md L81-82) suggests work/ files can hold `<!--` inside fences. Out of this request's scope. Listed for R2.
