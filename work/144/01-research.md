# 01 Research brief - 144
## Question
Item 144 (EFFICIENCY, FULL) asks for small test pins that kill the survivors and cover the unpinned clauses left by the 2026-11-30 run (work/144/request.md L9). There are seven targets:
- T1: 133 I3 l13 / A1 x1. `\b` is cut from the run-heading opener in `scripts/conjuncts.py::_last_run_rows`.
- T2: 133 A1 x4. `_in` uses `node.lineno`, and that is unpinned for multi-line nodes.
- T3: 133 A1 x2. The opener-line row: `i > starts[-1]` becomes `i > starts[-1] + 1`.
- T4: 134 A1 m3. The `^` in the refuses match (needs a two-digit count fixture).
- T5: 134. The three-match case of `_doc_paragraph`.
- T6: 135 A1 F1 (R-1, R-4). `test_added_docstrings` does not see `print(msg)` or f-strings that start with a field.
- T7: 135 I3 R-5. The guard list in the `added_report` docstring has no clause for the ls-tree failure.

For each target this brief gives what kills it, measured against today's code. This brief contains no ticker screen (step 3a does not apply).

Note on wording: in the request, "(x4)" and "(x2)" are A1's mutant ids (logs/audit/2026-12-01-133.md L85, L87). They are not repeat counts.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Prior work and status (repo evidence, path:line):
1. RI-002 is GUARDED, and 133/134 survivors are listed as near misses (not counted) routed to 144 [repo: logs/recurring-issues.md:33]. RI-012 is GUARDED. 135 closed the 117 diff-env note [repo: logs/recurring-issues.md:151].
2. The known red test on the branch today is `tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items`, which reads the pipeline state [repo: logs/audit/2026-12-09-141.md:87; logs/recurring-issues.md:196-200].
3. All three source items have A1 PASS with no Findings. Every target is listed by A1 as a follow-up, not as a defect [repo: logs/audit/2026-12-01-133.md:2,141-154; logs/audit/2026-12-01-134.md:2,208-216; logs/audit/2026-12-01-135.md:2,151-161].

T1 (`\b` in the opener):
4. `_last_run_rows` builds its opener as `"|".join(f"(?:{h})" for h in cp.RUN_HEADING.values())` and keeps rows with `i > starts[-1] and inside` [repo: scripts/conjuncts.py:429-436]. The code has not changed since A1 133.
5. `RUN_HEADING = {"05": r"## Test output\b", "06": r"## Tests re-run\b"}` [repo: scripts/check_pipeline.py:599].
6. `_section_flags` gives this: an "out" row that matches the opener opens a section (the row itself is False). An "out" row that matches `#{1,2} ` closes it [repo: scripts/check_pipeline.py:1902-1914].
7. `\b` "Matches the empty string, but only at the beginning or end of a word … `r'\bat\b'` matches … but not `'attempt'`" [https://docs.python.org/3/library/re.html]. So with `\b`, `## Test outputs (notes)` does not open a section. It does match `#{1,2} `, so it closes one. Without `\b` it opens a new last section.
8. I3 133 l13 SURVIVED (0 of 88) [repo: work/133/06-verification.md:659,3135], and so did A1 x1 [repo: logs/audit/2026-12-01-133.md:84,101]. A1 says l13 is not equivalent, and that no real step file has such a heading today [repo: logs/audit/2026-12-01-133.md:130-132].
9. A1's suggested fixture is "`## Test output (x)` + full table, then `## Test outputs (notes)` + a stale row for a removed key: expect MISSING, exit 1" [repo: logs/audit/2026-12-01-133.md:148-149]. By rule h [repo: scripts/conjuncts.py:53-57] and findings 6-7, the build reads only the full table, so the expected result is ALL_COVERED (exit 0). MISSING/UNKNOWN (exit 1) is what the l13 mutant gives. "Expect MISSING" fits the mutant, not the build. This is derived, not run (UNVERIFIED until I2 runs it). See Open question 1.
10. There is an existing harness to reuse: the `B1` dict and `test_b1_round_scope`, with `GONE`, `LESS`, `MISS_GONE` and `ALL_COVERED` [repo: tests/test_conjuncts.py:602-634].

T2 (`_in` on `node.lineno`):
11. `_in(node, window)` returns `window is None or window[0] <= node.lineno <= window[1]` [repo: scripts/conjuncts.py:150-151]. It is used for BoolOp operands, test nodes, keyed nodes and calls [repo: scripts/conjuncts.py:209-211,268].
12. Rule b, as documented, says "only nodes whose lineno is in [A, B]" [repo: scripts/conjuncts.py:14-17]. The pin therefore follows a written rule; it does not add a new one.
13. In Python, `lineno` and `end_lineno` "are the first and last line numbers of source text span" [https://docs.python.org/3/library/ast.html]. So the two differ only for a node that spans more than one line.
14. Today's a1 fixture `A1_SRC` puts every keyed or test node on one line (a bare `a` inside a multi-line `if (`/`while (`) [repo: tests/test_conjuncts.py:581-590]. So `node.lineno -> node.end_lineno` cannot change any result, which is why x4 SURVIVED [repo: logs/audit/2026-12-01-133.md:87,112].
15. A Compare written over two lines gives a node whose lineno differs from its end_lineno. For example: `def h(a, b):` / `    if (` / `        a` / `        > b` / `    ):` / `        pass`, where the Compare runs from line 3 to line 4. Derived from the rules:
    - Window `3-3`: the build lists its cmp keys, and the mutant gives `ERROR empty window`.
    - Window `4-4`: the build gives `ERROR empty window: lines 4-4 in h` (the Name `b` has no key, and a Compare test gets no `test` key), and the mutant lists the keys.

    The key text is expected to look like the existing `nt/cmp@+3.1:ge a > 1` / `:le` pair [repo: tests/test_conjuncts.py:357-359], with the multi-line segment collapsed to one space [repo: scripts/conjuncts.py:49-50]. These exact output lines have not been run: UNVERIFIED (I1/I2 to measure).

T3 (opener-line row):
16. Every B1 fixture puts the `_table` header (`| Key | Outcome |`) right after the opener [repo: tests/test_conjuncts.py:178-180,616-626]. Skipping the first row after the opener therefore loses only the header, which is why x2 SURVIVED [repo: logs/audit/2026-12-01-133.md:85,103,153-154].
17. A1 classes x2 as fail-closed: a skipped row can only give MISSING [repo: logs/audit/2026-12-01-133.md:142,154]. A fixture whose first line after the opener is the key row, e.g. `O5 + f"| {GONE} | KILLED |\n" + _table(LESS)`, gives ALL_COVERED on the build and MISS_GONE under x2. Derived, not run: UNVERIFIED.
18. I3's l10 (`>` -> `>=`) is equivalent, because the opener row's own flag is False [repo: logs/audit/2026-12-01-133.md:127-129]. No pin is asked for it.

T4 (`^` in the refuses match):
19. The test uses `pytest.raises(AssertionError, match=rf"^{n} module docstring paragraphs start with 'Item 9:', not 1 \(item 134\)")` [repo: tests/test_agent_tools.py:920-925].
20. pytest's `match` is "tested against the string representation of the exception … using re.search()" [https://docs.pytest.org/en/stable/reference/reference.html]. `^` "Matches the start of the string" [https://docs.python.org/3/library/re.html]. Without `^`, `0 module …` would also be found inside `10 module …`.
21. Dropping `^` (A1 m3) SURVIVED (0 of 230) [repo: logs/audit/2026-12-01-134.md:163,181,199-201].
22. Dropping `^` only widens the match, so no positive `pytest.raises(match=...)` case can fail under it. A two-digit fixture whose expected count is right (e.g. 10 paragraphs, n=10) passes either way. To kill m3, a test must show that the anchored pattern does *not* match a wrong count: for n=0, the text produced for 10 paragraphs must not match. That needs the pattern in one place (a constant or helper) that both the positive and the negative test use. A1 offered this, or dropping the `^` claim [repo: logs/audit/2026-12-01-134.md:212-214]. This is reasoning from findings 19-20, not run: UNVERIFIED. If the pattern moves into a shared constant, the m3 mutant row's anchor text changes too.

T5 (three matches):
23. `_doc_paragraph` asserts `len(paras) == 1` and names the count in the message [repo: tests/test_agent_tools.py:885-889]. `DOC_PICK_REFUSED` has only `none` (0), `two` (2) and `inside` (0) [repo: tests/test_agent_tools.py:913-917].
24. 134's own 05 says the rule "is pinned for 0 and 2 matches only. 3 or more is not tested" [repo: work/134/05-build-report.md:761; work/134/06-verification.md:40]. A1 134 measured no mutant for this case; its suggested text is "a `three` fixture in DOC_PICK_REFUSED costs one id" [repo: logs/audit/2026-12-01-134.md:215].
25. One mutant such a fixture would kill (derived, not run, UNVERIFIED): `len(paras) == 1` -> `len(paras) % 2 == 1`. That mutant still refuses 0 and 2 but returns a paragraph for 3. R3/I1 should name the real kill target.

T6 (test_added_docstrings blind spots):
26. The walk keeps only `print(...)` calls and joins only the str Constant parts of `args[0]` (a JoinedStr's values, or the arg itself) [repo: tests/test_pipeline_check.py:7556-7564]. "JoinedStr: An f-string, comprising a series of FormattedValue and Constant nodes" [https://docs.python.org/3/library/ast.html].
27. So `print(msg)` gives text "" (a Name is not a Constant), and `print(f"{'ADDED'}: …")` gives text starting ":". Neither starts with `ADDED:`, so neither is checked. A1 measured A-name and A-fieldfirst as SURVIVED (0 of 80) [repo: logs/audit/2026-12-01-135.md:73-74,94-96].
28. Today `added_report` [repo: scripts/check_pipeline.py:2338-2405] has 13 `print` calls (see Numbers). Three of them do not start with a literal, and any new assert must allow them:
    - L2354 `print(ADDED_USAGE, file=sys.stderr)` (a Name).
    - L2397 `print(f"{ref}: not computed ({why})")` (field first).
    - L2402 `print(f"{ref}: k = …")` (field first).

    L2404 `f"  {ref}:…"` starts with the Constant `"  "`. A1's suggested assert ("first part is a str Constant, or starts with `{ref}`", other than the ADDED_USAGE print) matches this list [repo: logs/audit/2026-12-01-135.md:154-157].
29. L2397 prints `not computed` without `ADDED:` and without an `(item N)` tag. The existing `items`/`added` asserts do not select it [repo: tests/test_pipeline_check.py:7564-7571]. The new assert should not count it as an ADDED guard.
30. Whether CPython 3.10-3.13 ever puts an empty leading Constant before a field-first FormattedValue, or splits a JoinedStr built from implicit concatenation (L2367-2368) differently: UNVERIFIED. I2 should check on 3.11 and 3.13 (3.10 is not installed, RI-008) [repo: logs/audit/2026-12-01-133.md:37].
31. Residuals R-2 (t-string, 3.14) and R-3 (`sys.stdout.write`/`logging`) are not in this request [repo: work/135/03-handoff.md:87; work/144/request.md:9].

T7 (docstring guard list):
32. The `added_report` docstring names these guards: diff env, pathspec env, glob/magic path, branch read, fetch_coverage not "full", shallow clone, path matching no file in HEAD [repo: scripts/check_pipeline.py:2339-2346]. It names no clause for the ls-tree failure guard `print(f"ADDED: not computed ({why}) (item 117)")` after `_git_ok("ls-tree", …)` [repo: scripts/check_pipeline.py:2381-2385]. That guard is covered only by the tag pin [repo: logs/audit/2026-12-01-135.md:138-139; work/135/03-handoff.md:87].
33. The existing docstring pin `A127` checks one phrase only [repo: tests/test_pipeline_check.py:7211,7550]. A new clause needs its own pinned text, or nothing catches its later removal.
34. `scripts/check_pipeline.py` is in `RULE_PATHS` [repo: scripts/check_pipeline.py:631]. A docstring edit there makes the branch a rules branch under run-item's rule [repo: .claude/commands/run-item.md:12-13].

Same-day overlap:
35. 143 runs on the same branch today. Its request says "templates build-report.md and verification.md ask each round to repeat the full mutant table … Pinned by tests" [repo: work/143/request.md:15]. That is A1 133's follow-up 1 (C3), so 144 must not repeat it. The two items may both touch tests/test_pipeline_check.py. Whether 143's tests touch the same file region is UNVERIFIED.
36. Side note: the current re docs page says `re.match()` "has been soft deprecated in favor of the alternate `prefixmatch()` name" (Python 3.15) [https://docs.python.org/3/library/re.html]. The repo targets 3.10+ [repo: scripts/conjuncts.py:6-7], so new pins should keep `re.match`/`.match` as the existing code does. Information only.

## Numbers used (show the math)
- 133 base ids: 88 at f3cea6d [repo: logs/audit/2026-12-01-133.md:100]. 134: 230 at 15b9a50 [repo: logs/audit/2026-12-01-134.md:76]. 135 selection: 80 at 1afd49b [repo: logs/audit/2026-12-01-135.md:93]. These are past counts. The new ids per file are for I1 to count. They are not predicted here.
- `print` calls in `added_report` today (scripts/check_pipeline.py): L2354, 2359, 2363, 2367, 2372, 2376, 2379, 2384, 2387, 2391, 2397, 2402, 2404 = 13. This equals A1 135's "13 prints" [repo: logs/audit/2026-12-01-135.md:36].
- Texts starting `ADDED:`: L2359, 2363, 2367, 2372, 2376, 2379, 2384, 2387, 2391 = 9. Of these, the ones containing `not computed` are all except L2391 ("0 open branches") = 8. This matches `len(added) == 9`, `len(guards) == 8` [repo: tests/test_pipeline_check.py:7569-7570].
- Guards named in the docstring: 7 (finding 32). Guard prints with `not computed`: 8. The diff-env guard is one print inside a loop over 2 variables (L2357-2360), and the pathspec guard is one print over 4 (L2361-2364). Docstring clause to print: diff env -> 2359, pathspec -> 2363, glob/magic -> 2367, branch read -> 2372, fetch_coverage -> 2376, shallow -> 2379, ls-tree failure -> 2384 (**no clause**), no file -> 2387. That is 8 prints minus 7 clauses = 1 unnamed (L2384).
- T4: the string "10 module …" contains "0 module …" starting at index 1, so `re.search` without `^` finds it, and with `^` it cannot (finding 20).
- T2 fixture lines: def on line 1, Compare from line 3 to line 4, so loc `+2` (3 - 1), following rule f "Body loc `+<node lineno - def lineno>`" [repo: scripts/conjuncts.py:45].

## Fit for a ~$3k account
This is tooling only: scripts/conjuncts.py, tests/test_conjuncts.py, tests/test_agent_tools.py, tests/test_pipeline_check.py, and possibly a docstring in scripts/check_pipeline.py. Nothing under ccbot/, config/, broker or order paths changes. There is no effect on the $3k price cap, assignment, dividends, taxes, commissions or liquidity rules. No ticker screen is involved. Paper trading only, per CLAUDE.md.

## Open questions
1. T1 expected result: A1 133 follow-up 2 says "expect MISSING, exit 1" for the build. Rule h gives ALL_COVERED for the build and exit 1 only under the mutant (finding 9). R3 should settle which side is meant and state the build's expected result from rule h. Alternatively, invert the fixture (partial table under `## Test output`, full table under `## Test outputs (notes)`) so that the build gives MISS_GONE and the mutant ALL_COVERED.
2. T4: R3 chooses between (a) a shared pattern constant plus a negative test (n=0 against a 10-paragraph text), and (b) dropping the `^` from the pattern and the plan claim. A1 134 accepts either [repo: logs/audit/2026-12-01-134.md:212-214]. Option (a) changes the m3 row anchor.
3. T5: no measured mutant exists. R3/I1 should name the kill target (finding 25 is one candidate) so the pin is not presence-only.
4. T6: the allow-list wording ("Name `ADDED_USAGE` on stderr; field-first only `{ref}`") needs to be checked against 3.11 and 3.13 AST output (finding 30).
5. T7 touches a RULE_PATHS file (finding 34). Does run-item need the person's OK for a docstring-only edit to scripts/check_pipeline.py? 143's request asked for one for its rule text [repo: logs/audit/2026-12-09.md:21]. R3 should check run-item.md L12.
6. Possible file overlap with 143 in tests/test_pipeline_check.py (finding 35). The order on the branch is for the orchestrator.
