# 01 Research brief - 122
## Question
How can the mutant-table row count in 05/06 come from the runner's own printed `ROWS n` line, not from a number someone typed, so that a 05/06 whose stated count differs from its table is flagged by a script (request "Done looks like")? What does the evidence show about how the 24-vs-23 error spread, what mutant tables and runners look like today, and which existing checks a new check would sit next to?

Read first: logs/recurring-issues.md. RI-006 (Hand-counted totals; GUARDED; occurrence 2 is this item, L83: "Guardrail 019 covers fact-check rows only, not mutant tables -> 122"). Related entries: RI-012 (guessing a type from a substring of free text: relevant to how a check finds "the mutant table"), RI-001 (counts measured, not assumed), RI-015 (mutant runs, env line). No earlier log entry covers mutant row counts.

## Findings (one claim per line, each with [source URL] or UNVERIFIED)
Repo evidence (cited as file:line, read by me on branch daily-fixes/2026-11-28).

F1. 114/05's mutant kill table has 23 body rows, L128-L150 (I3b, I3c, B5, I3e, B1, B2, B3, S1-S16). The same file, L157, says "Count: 21 of 24 rows killed, 3 equivalent" [work/114/05-build-report.md L126-L157]. Both numbers are wrong: the table shows 20 killed + 3 equivalent (S7, S11, S15) = 23 (see Numbers).
F2. 114's I2 runner printed no `ROWS` line. Its output (L188-L254) is per-row lines, then `RESTORED sha256 ...` [work/114/05-build-report.md L188-L254].
F3. 115's I2 runner printed `ROWS 57 OK 57 DEVIATION -` [work/115/05-build-report.md L422]. 115/05 L304 restates it: "Rows: 57 (24 new + 23 from 114 + 10 M-forms)". The measured table is L241-L297 = 57 rows [work/115/05-build-report.md L239-L297]. Across all of work/, that is the only `ROWS n` runner line; the other hits for `ROWS` are the request, the audit and an unrelated constant `ROWS = 300` in tests/test_missing_inputs.py L28 [Grep `^ROWS |`ROWS` over the repo].
F4. The typed "24" for 114's table appears in more places than A1's F-2 lists. A1 names 114/04, 114/05 ("21 of 24"), 114/06 and 115/04 [logs/audit/2026-11-28-115.md L88-L89, L106-L108]. The full list:
  - 114/04 L73 ("24 rows: I3b, I3c, B5, I3e, B1, B2, B3, S1-S16"), L108, L115 ("05 carries the 24 strings"), L153 [work/114/04-build-plan.md].
  - 114/05 L157 and L273 [work/114/05-build-report.md].
  - 114/06 L10 ("all 24 rows") and L134 ("21 of 24 rows killed") [work/114/06-verification.md].
  - 114/07 L4 ("all 24 rows") [work/114/07-audit-task.md].
  - 115/04 L106 ("114's 24 rows") [work/115/04-build-plan.md].
  So the typed number started in 04 (L73). It reached 05, 06 and 07, and the next item's 04, without any runner output saying it.
F5. 114/04 L73 lists exactly 23 ids next to the number "24". So the count did not even match the plan's own list [work/114/04-build-plan.md L73].
F6. 115's I2 caught it by counting (Deviation 1), and 115's I3 confirmed it by counting 114/05 L128-L150 by hand [work/115/05-build-report.md L442; work/115/06-verification.md L23]. 115's I3 compared its own runner with 05's by script ("57 57", "rows differing: none") [work/115/06-verification.md L190]. That compared the two runs, not a stated count with a table.
F7. Mutant runners are not repo files. Each agent writes its own in its scratch dir: 114 I2 `<scratch>/tools/mut.py`, 114 I3 `<scratch>/tools/run.py` + `i3plug.py`, 115 I2 `tools/mut.py`, 115 A1 `tools/mut.py` [work/114/05-build-report.md L109; work/114/06-verification.md L80; work/115/05-build-report.md L306; logs/audit/2026-11-28-115.md L13]. The repo's scripts/ has no mutant runner: it holds fetch_real_data, make_synthetic, diff_reports, check_handoff, commit_step, probe_guardrails, check_pipeline [Glob scripts/**/*.py; Grep "mutant" in scripts/: only two docstring mentions, check_pipeline.py L225/L230]. So no shared code fixes a `ROWS n` format today. The format has to be set by rule text (agent files and templates) or by a new repo runner.
F8. Mutant tables in 05/06 have no common shape. Each first header cell is one of `ID`, `Id`, `Mutant` or `Row`, and the columns differ. I found 21 table headers of these forms in 05/06 of items 087-117, e.g. 087/05 L100 and L229, 109/05 L62, 114/05 L126 and L171, 115/05 L208 and L239, 117/06 L32 [Grep `^\| ?(Id|ID|Mutant|Row|M#|Mut)\b` over work/*/0[56]-*.md]. One file can hold more than one table:
  - 114/05: 23-row kill table + 10-row M-form table.
  - 115/05: a 04 strings table (L208) + the 57-row measured table (L239).
  So a check cannot safely infer "the mutant table" from header text (RI-012 class). The table needs an explicit marker.
F9. Neither templates/build-report.md nor templates/verification.md has a mutant-count field. 05 has `Suite:` (L11) and `Scratch dir:` (L2); 06 has `Scratch dir:`, `Recurring issues checked:` and `check_pipeline line:` [templates/build-report.md; templates/verification.md]. templates/build-plan.md L14 has the 114 "Compound checks" line (one mutant per conjunct) but no count rule [templates/build-plan.md L14].
F10. The closest precedents are check_handoff.py and the 082 Suite check:
  - scripts/check_handoff.py counts fact-check rows by script: lines starting with `|`, minus the header and delimiter, minus rows starting `|-`. It flags "Totals say {total} rows, table has {rows}" [scripts/check_handoff.py L47-L50, L108-L117]. This is guardrail 019 (RI-006).
  - check_pipeline.py's 082 Suite check makes an item's 05 (from SUITE_FROM = 87 on) have exactly one column-0 `Suite:` line outside code fences and HTML comments, equal as a whole string to the last I2 log tests field. Otherwise it is INCOMPLETE, exit 1, gated by 084's _rule_seen [scripts/check_pipeline.py L130-L136, L460-L462, L988-L991, L1148-L1150].
F11. check_pipeline.py already has a fence-aware line reader. `_md_lines` gives each line a state of "out", "mark" or "in" (inside a fence), and drops HTML comments first [scripts/check_pipeline.py L689-L709]. A runner's `ROWS n` line pasted inside a code fence has state "in"; a markdown table outside fences has state "out". The check can read both with this one reader.
F12. Adding a new `*_FROM` cutoff to check_pipeline.py has a known cost. tests/test_pipeline_check.py::test_from_site_census asserts `len(SITE_ROWS) == 17`, and that the `*_FROM` comparison sites in check_pipeline.py equal SITE_ROWS exactly. Each row names a FROM kill test and a FROM-1 kill test. A new cutoff such as `MUTANT_ROWS_FROM` therefore needs a new SITE_ROWS row with two boundary tests, and the 17 changes [tests/test_pipeline_check.py L6169-L6253]. test_from_values pins 7 cutoffs by value [L6148-L6152].
F13. The 04 author (I1) has no shell: i1-reviewer.md has `tools: Read, Write, Glob, Grep, WebSearch, WebFetch` [.claude/agents/i1-reviewer.md L4]. So 04 is written before any runner exists and cannot paste a `ROWS n` line. The request's "04/05/06" can hold for 05 and 06 only. 04 can avoid typing a number, or its count can be checked by script against its own table.
F14. No open item after 118 has a 05 or 06 yet: work/119-123 contain only request.md [Glob work/1{19..23}/*]. A cutoff at 122 or above would leave no in-flight 05/06 unchecked by surprise.

External sources.
F15. A GFM table is a header row, a delimiter row, then zero or more body rows. "The table is broken at the first empty line, or beginning of another block-level structure." [https://github.github.com/gfm/#tables-extension-]
F16. In GFM, a pipe inside a cell is written `\|`, also inside code spans. Leading and trailing pipes are optional. Body rows may have a different number of cells from the header (short rows get empty cells, extra cells are ignored) [https://github.github.com/gfm/#tables-extension-]. So a body row is best counted as a line, not by its cells. Leading pipes being optional means "line starts with `|`" is a house convention, not a spec rule. Every 05/06 table I read uses leading pipes (F1, F3, F8).
F17. "The content of a code fence is treated as literal text, not parsed as inlines." A closing fence uses the same character as the opener, at least as many times, and is followed only by spaces or tabs [https://spec.commonmark.org/0.31.2/#fenced-code-blocks]. So `|`-lines inside a pasted runner output are not a table. The check must skip them when it counts table rows, and read the `ROWS` line from there.
F18. `re.fullmatch` returns a match only "if the whole string matches the regular expression pattern" [https://docs.python.org/3/library/re.html]. A `ROWS` line read with fullmatch on the stripped line can't be found inside other text, such as a test id holding "ROWS 5" (RI-012 practice, like check_pipeline's anchored SUMMARY_LINE, scripts/check_pipeline.py L510-L518).
F19. pytest writes a JUnit XML result file with `--junit-xml=path` [https://docs.pytest.org/en/stable/how-to/output.html]. A1's 115 runner took failed ids from the junit XML [logs/audit/2026-11-28-115.md L45-L46]; the 114/115 I2 runners used a hook plugin [work/114/05-build-report.md L115]. Either way, the runner already holds its row list in code, so printing `len(rows)` costs one line. That is shown by 115/05 L422.
F20. Whether pytest or Python has any built-in mutant-count facility: none known. pytest has no mutation-testing feature in the docs I read [https://docs.pytest.org/en/stable/how-to/output.html]. Any `ROWS n` line is our own convention. UNVERIFIED for third-party plugins (not searched; not needed).

## Numbers used (show the math)
- 114/05 kill table: body rows L128..L150 → 150 − 128 + 1 = 23. Ids: I3b, I3c, B5, I3e, B1, B2, B3 = 7; S1..S16 = 16; 7 + 16 = 23.
- 114/05 equivalent rows: S7, S11, S15 = 3 (L141, L145, L149). Killed = 23 − 3 = 20. The stated "21 of 24" assumed 24 − 3 = 21. Both numbers are off by 1.
- 114/05 M-form table: L173..L182 → 182 − 173 + 1 = 10 (M82-M88 = 7, M73-M75 = 3).
- 115/05 measured table: L241..L297 → 297 − 241 + 1 = 57. 24 new (N1-N8 = 8, C1-C4 = 4, P1-P7 = 7, K1-K5 = 5; 8 + 4 + 7 + 5 = 24) + 23 (114) + 10 (M-forms) = 57 = runner `ROWS 57`. 115's 04 implied 24 + 24 + 10 = 58 (115/05 L442: "57 rows in total, not 58").
- Places the typed 24 appears (F4): 114/04 ×4 (L73, L108, L115, L153), 114/05 ×2, 114/06 ×2, 114/07 ×1, 115/04 ×1 = 10. A1's F-2 named 4 files; this list adds 114/04 L115, 114/05 L273, 114/06 L10 and 114/07 L4.
- SITE_ROWS: 17 now; one new `*_FROM` site → 18 (F12).
All line ranges are from the Read tool's line numbers, not counted by eye. R3/I3 should recompute these with a script (that is the point of the item).

## Fit for a ~$3k account
Process and test-only item: no strategy, order, broker, ticker or data path. The $3k limits (100-share lots under ~$30, assignment, dividends, short-term tax, commissions, spreads, OI) do not apply. The gain is indirect: counts in audit evidence can be trusted without someone re-reading the table.

Options for R2/R3 (research, not a decision):
- (A) Rule + check, smallest. Template field in 05 and 06, e.g. a column-0 `Mutant rows: <n>` line placed right above the measured mutant table. Agent-text rule (i2, i3, a1, run-item): the runner prints `ROWS <n>`, and that line is pasted inside the runner-output fence. check_pipeline (new cutoff, F12 cost) flags INCOMPLETE when:
  - the marker's n differs from the body-row count of the table under it (counted with `_md_lines` "out" lines; F11, F15-F17);
  - or it differs from the fenced `ROWS <n>` line (fullmatch, F18);
  - or a 05/06 has a `ROWS` line and no marker, or the reverse.
- (B) Shared repo runner (e.g. scripts/mutants.py) that prints `ROWS n` and writes the table itself, so the count and the table come from one place. Bigger scope: today every agent writes its own runner (F7).
- (C) Test-only check (a pytest over work/*/05,06) instead of a check_pipeline entry. That skips the cutoff/SITE_ROWS cost, but it doesn't show up in the daily check_pipeline output that A1 reads.

## Open questions
1. Which table does a `ROWS n` bind to when a 05 has more than one (114/05: 23 + 10 under one runner; F8)? One marker per table with a per-table `ROWS` line? Or one table that holds every runner row, as 115/05 L239 does? R3's call.
2. Does BUILD (the unmutated baseline line) count as a row? 115's `ROWS 57` excludes it, and so does its table (F3). Write it down either way.
3. 04 (I1, no shell; F13): forbid a typed row number in 04 (list ids only), or have the check count 04's mutant table too? The request names 04, but "Done looks like" names only 05/06.
4. Cutoff value and gating: a new `*_FROM` at 122 or above (F14). Gate it with 084's _rule_seen like SUITE? Then the census needs one new row (F12).
5. Should A1's audit files (logs/audit/*.md, which also carry mutant tables; logs/audit/2026-11-28-115.md L48-L61) be in scope? They sit under logs/, outside 05/06, and the request does not ask for them.
6. Should the 10 existing typed "24"s (F4) be corrected in place, or left as history with this item as the record? Earlier practice (019) corrected the hand-off. Here they are in completed items on PR #41.
