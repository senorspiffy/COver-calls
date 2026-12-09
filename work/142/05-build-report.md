# 05 Build report - 142
Scratch dir: /tmp/scratch/i2-142-r1-uhaqsjz1
## Changes made (file: what changed)
Notation (04 C6): this file never writes the literal HTML comment delimiters. OPENER/CLOSER (or `MD_OPEN`/`MD_CLOSE`) stand for them, also inside every pasted output below: each paste marked "(delimiters shown as OPENER/CLOSER)" was passed through `sed -e 's/\x3c!--/OPENER/g' -e 's/--\x3e/CLOSER/g'`, the only change made to it.

- scripts/check_pipeline.py: after `FENCE_OPEN` the constants `MD_OPEN, MD_CLOSE`, `BLOCK_OPEN`, `ATX`, `TICKS` and the helpers `_fence_open`, `_para_end`, `_md_inline`, then the new `_md_lines` (the whole-text `re.sub` is gone). The code is 04 Files 1 byte for byte (the lister keys below equal 04's predicted keys one for one). Docstrings: `_md_lines` holds the return value, R-a to R-g in 03 Decision 2's words with R-e2 (C1), G1-G8 with their fixture ids, and the "row n is line n" sentence (04 Files 1 list); `_md_inline` holds R-e/R-e2 and the loop-bound sentence. Module docstring ADOPTS (c1) now says "(n = the 1-based line of request.md; _md_lines keeps one row per line, item 142)"; REAL-DATA FIELD says "fences are tracked before comments (item 142, _md_lines R-b)" in place of the item-077 limit sentence; `mutant_base_problems` says "(1-based line of the file; item 142)". No line of the file holds a literal OPENER (`grep -c` on the delimiter prints 0).
- tests/test_pipeline_check.py: `MD_FIXTURES` F1-F40 (04 T1, escaped delimiters; F1's id is `F1 reconstructed (138/06 L190)`), `test_md_lines_comment_rules` (parametrized, asserts the whole `(rows, False)`), `test_md_lines_readers_on_f1_f11`.
- tests/test_md_comments.py: `WIDE_SCOPE`; `scope_files` loops over `(dir, glob)` pairs; `test_repo_markdown_comments_closed` splits old and new scope, prints `<n> new-scope files, <m> openers`, pins `>= 11` and `>= 20`; `test_scope_pins` uses `REPO / d in p.parents` and adds work 1129 and logs/audit 120; `_scope_tree` writes `work/001/a.md` and `logs/audit/a.md`; `test_scope_ignores_worktrees` expects 6 files and that `work/x.md` and `work/001/sub/y.md` are left out; SCAN_FIXTURES `reopen_short`; `test_reopen_counts_two_openers`; `test_scan_paths_names_relative_path`; MISSING `missing_dir`, `empty_work`, `empty_audit`; the closer assert in `test_closer_dropped_from_head_copy_hides_headings`; `SPLITLINES_ONLY`, `_scoped_texts`, `test_md_lines_keeps_line_numbers`, `test_md_lines_agrees_with_comment_scan`; docstring Scope and "Closed by item 142" sentence (04 Files 4).

No template, agent, ccbot/ or config/ file changed.

## Connectivity check
- [x] every new function/rule is used: `_md_lines` calls `_fence_open` and `_md_inline`; `_md_inline` calls `_para_end`; `_para_end` calls `_fence_open`; `MD_OPEN`/`MD_CLOSE`/`BLOCK_OPEN`/`ATX`/`TICKS` are read by those functions. `_md_lines` keeps its 11 check_pipeline callers and conjuncts.py L443 (signature and return shape unchanged; `--added` k = 0 on both open branches, below). New tests: each new test function is collected (41 + 8 new ids in the runs below); `WIDE_SCOPE` is read by `scope_files` and `_in_wide_scope`; `SPLITLINES_ONLY` by the agreement test; `_scoped_texts` by both real-tree tests; MISSING entries by `test_missing_inputs`.
- [x] every input has a source, every output has a consumer: input is a markdown text (callers read it through `_read` or `git show`); output `(rows, open_at_end)` goes to the same readers as before. Test outputs: pass/fail, the printed `new-scope` line and the G7 exclusion list (pasted below).
- [x] every branch ends in a defined result: `_md_inline` returns on `k == -1` (no OPENER left) and on a later-line close; a comment with no closer is text (`kept + s[i:k + 4]`, reading goes on); the loop bound ends in `RuntimeError` (never reached on the 40 fixtures or the 1270 scoped files, which all pass). `_md_lines`: a fence line, an inline line, a block comment closed on its line, closed later, or unclosed (rows to the last line, then `break`). Missing inputs: a missing or empty scope dir is the message `no files under <dir>` (MISSING[missing_dir], [empty_work], [empty_audit]); a splitlines-only file is left out of 3b only after the assert names its reason, and the list is printed.
- [x] no leftover TODOs or unused files: `git diff -U0 | grep -nE "^\+.*(TODO|FIXME)"` prints nothing. No new file.
- Missing-data grep (item 014): `grep -rnE "fillna|nan_to_num|or 0|else 0|pd\.notna\(.*\) and|is not None and|max\(1,|min\(1,|\.get\([^)]*, 0\)" ccbot/ | wc -l` printed `38`; no ccbot/ or config/ file changed, so 0 new or changed hits there. The same pattern over this build's added lines (`git diff -U0 | grep -nE "^\+.*(<pattern>)"`) gives 2 hits, both `is not None and`: `if t is not None and (k == -1 or t.start() < k):` (t is a regex match object; None means "no backtick string at or after i", which goes to the OPENER branches, no value is defaulted) and `if x is not None and not _para_end(lines[x]):` (x None means "no closer before the paragraph ends", so the OPENER is text, R-e). No dataclass field and no numeric default added (014). No `<`/`>` test on a float: `t.start() < k` compares two ints from `str.find`/`re` (never NaN).

## Test output (pasted, not summarized)
Environment (RI-015, item 107). Every python3, pytest, lister and mutant command below except the plain full-suite runs carried both variables. The first pyc dir was `/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-32u0qwmz`; after the plain full-suite run (no guard, as run-item asks for the Suite line) I made a new one with the same mkdtemp command and used it from then on:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m
```
No `-I`/`-E` command was run by me.

T1 red run on the base code (04 Expected result). A scratch worktree of d89968e (`git worktree add --detach /tmp/scratch/i2-142-r1-uhaqsjz1/red-wt d89968e`, removed after) with only the two new test files copied in (`git status --short` there: ` M tests/test_md_comments.py`, ` M tests/test_pipeline_check.py`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k md_lines_comment_rules 2>&1 | tail -30 | sed 's/ - .*//'
tests/test_pipeline_check.py:8963: AssertionError
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F2]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F3]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F4]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F5]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F6]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F7]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F8]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F9]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F10]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F11]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F12]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F13]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F14]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F17]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F18]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F20]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F21]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F22]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F23]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F26]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F28]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F31]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F32]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F34]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F36]
FAILED tests/test_pipeline_check.py::test_md_lines_comment_rules[F38]
27 failed, 13 passed, 850 deselected in 6.53s
$ ... python3 -m pytest -q -p no:cacheprovider -rf tests/test_pipeline_check.py tests/test_md_comments.py -k "md_lines and not comment_rules" 2>&1 | grep -E "^(FAILED|E   +(AssertionError|assert))|passed|failed" | head -20
E       AssertionError: assert (None, None) == ('PASS', 'none')
E       AssertionError: assert ['logs/recurr...doff.md', ...] == []
E       AssertionError: ['logs/recurring-issues.md:8', 'logs/recurring-issues.md:9', 'logs/recurring-issues.md:10', 'logs/recurring-issues.md:11', 'logs/recurring-issues.md:12', 'templates/daily-audit.md:4', ...]
E       assert ['logs/recurr...it.md:4', ...] == []
FAILED tests/test_pipeline_check.py::test_md_lines_readers_on_f1_f11 - Assert...
FAILED tests/test_md_comments.py::test_md_lines_keeps_line_numbers - Assertio...
FAILED tests/test_md_comments.py::test_md_lines_agrees_with_comment_scan - As...
3 failed, 944 deselected in 2.10s
```
27 failed, 13 passed, as 04 predicted (the failed set is exactly 04's R list: F1-F14, F17, F18, F20, F21, F22, F23, F26, F28, F31, F32, F34, F36, F38). The readers on base, same worktree: `_adopt_rows(F11)` = `[(2, '0000000000000000000000000000000000000000')]`, `_i3_verdict_text(F1)` = `(None, None)`, `_suite_lines(F1)` = `[]` (04: F1 `(None, None)`, F11 `[(2, ...)]`). 3a and 3b fail on base (3b first entries `logs/recurring-issues.md:8` ... `templates/daily-audit.md:4`).

T1/T2/T3/T4/T5 green at the build tree (same bytes as the build commit; the docstring-only edit after this run was re-run with the same result: `98 passed, 849 deselected in 2.57s` for `-k "md_lines or md_comments"`):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-32u0qwmz python3 -m pytest -q -p no:cacheprovider tests/test_pipeline_check.py -k md_lines 2>&1 | tail -3
.........................................                                [100%]
41 passed, 849 deselected in 0.97s
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-32u0qwmz python3 -m pytest -q -p no:cacheprovider tests/test_md_comments.py -s --durations=3 2>&1 | grep -E "FAILED|passed|failed|new-scope|left out|s call"
1252 new-scope files, 20 openers
........................................................left out (G7): 10: ['work/096/03-handoff.md', 'work/104/01-research.md', 'work/104/03-handoff.md', 'work/106/01-research.md', 'work/106/03-handoff.md', 'work/111/01-research.md', 'work/117/05-build-report.md', 'work/126/02-improvements.md', 'work/126/06-verification.md', 'work/142/04-build-plan.md']
0.52s call     tests/test_md_comments.py::test_md_lines_agrees_with_comment_scan
0.37s call     tests/test_md_comments.py::test_md_lines_keeps_line_numbers
0.27s call     tests/test_md_comments.py::test_repo_markdown_comments_closed
57 passed in 1.41s
```
T4: `1252 new-scope files, 20 openers` (>= 1249 and >= 20; 3 more files than C2's 1249 at 08:34 UTC: 142's own 02, 03 and 04 came after it; 04 allows more), 0 messages, pins 1129/120 hold. T3: 3a and 3b pass; run times 0.37 s and 0.52 s. T3b's printed exclusion list has 10 files (Deviation 1). T2 and T5 are in the full suite below (all passed).

T6 effect gate (03 step 6, 04 T6). Full clone (`git rev-parse --is-shallow-repository` printed `false`). Base copy: `git show HEAD:scripts/check_pipeline.py > /tmp/scratch/i2-142-r1-uhaqsjz1/old_cp.py` (HEAD = d89968e, the item's base; exit 0). Run 09:26 UTC on the build tree.

(a) Rows diff, base `_md_lines` against the new one over every scoped file (1270: old scope plus work/*/*.md and logs/audit/*.md, `scope_files`). Script `/tmp/scratch/i2-142-r1-uhaqsjz1/rowsdiff.py`: the base rows are merged rows (a multi-line comment removes rows), so it maps each original line to the base row its first visible character lands in and compares, per line, the visible text and state. Kinds: `restored` (more text, base text is a prefix), `restored-prefix-changed` (more text, base text not a prefix of the new row, i.e. text inside the line came back), `hidden` (less text), `state` (same text, other state), `kept-empty` (wholly inside a comment in both; the base dropped the row, the new reader keeps it empty, R-a; counted, not listed). Whole output (delimiters shown as OPENER/CLOSER):
~~~
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m python3 /tmp/scratch/i2-142-r1-uhaqsjz1/rowsdiff.py /home/claude/cover-calls /tmp/scratch/i2-142-r1-uhaqsjz1/old_cp.py /tmp/scratch/i2-142-r1-uhaqsjz1/rowsdiff.json
logs/recurring-issues.md:190 restored-prefix-changed: 'Guardrail(s) added: 2026-11-30 A1 daily commit closes the comment (restores the format block). Built (139, not merged). Was proposed (139): a test that every `` before the next `' [out] -> 'Guardrail(s) added: 2026-11-30 A1 daily commit closes the comment (restores the format block). Built (139, not merged). Was proposed (139): a test that every `OPENER` in logs/recurring-issues.md, templates/*.md and .claude/**/*.md has a matching `CLOSER` before the next `OPENER`, and that each `## RI-` heading is outside a comment.' [out]
logs/recurring-issues.md:191 restored: '' [gone] -> '**Move to GUARDED when:** 139 is merged to main and, on a scratch worktree of main, M1 is KILLED and the 8c9d8b3 copy in place of logs/recurring-issues.md fails naming logs/recurring-issues.md:6.' [out]
logs/recurring-issues.md:192 restored: '' [gone] -> 'Occurrences: 1' [out]
logs/recurring-issues.md:193 restored-prefix-changed: "'` = 0; found by R3 on 132 (side note), confirmed by A1" [out] -> "- 2026-11-30 | 139 | logs/recurring-issues.md L6 (since 5b11308) | `grep -c -- 'CLOSER'` = 0; found by R3 on 132 (side note), confirmed by A1" [out]
work/003/04-build-plan.md:115 restored-prefix-changed: '   - Add a 6th map column, `Feasibility`, with this comment: ``' [out] -> '   - Add a 6th map column, `Feasibility`, with this comment: `OPENER Required for every filter or window rule (universe/price/asset cap, liquidity, DTE, delta, weekday): "<n pass> of <n checked>, <date range>, <command or test>". 0 or blank → Status BLOCKED. Other steps: "–". CLOSER`' [out]
work/003/04-build-plan.md:116 restored-prefix-changed: '   - Add a section `## Missing inputs` with a table `| Input (where it enters) | When absent | Reason code / report text |` and this comment: ``' [out] -> '   - Add a section `## Missing inputs` with a table `| Input (where it enters) | When absent | Reason code / report text |` and this comment: `OPENER Every optional input a step reads. Absent never means none, 0, a default or a pass. CLOSER`' [out]
work/067/04-build-plan.md:31 restored: '   ' [in] -> '   OPENER Required when the item changes ccbot/realtest.py or a module/file it reads (list in work/067/03-handoff.md). Paste: before/after SHA, --data path(s) and their hash, python/pandas version, the command, and the whole output down to TOTAL. Otherwise: `not required (<git diff --stat file list>)`. CLOSER' [in]
work/070/01-research.md:38 restored-prefix-changed: "- P1. For each item with ID ≥ WHOLE_DIFF_FROM: collect the files of every non-merge commit after UNTRACKED_FROM that contains one of the item's 01-06 step files. If any of them matches TRIGGER, then for each of 05 and 06 that exists, take the text from `## Real-data effect (diff_reports output, pasted)` to the next `## ` heading, drop `` comments, and require a line matching the F3 TOTAL format. Otherwise add `05 Real-data effect has no diff_reports TOTAL line (<sha7> changes <files>; item 070)` (06 the same). [design from F3-F5, F14-F18]" [out] -> "- P1. For each item with ID ≥ WHOLE_DIFF_FROM: collect the files of every non-merge commit after UNTRACKED_FROM that contains one of the item's 01-06 step files. If any of them matches TRIGGER, then for each of 05 and 06 that exists, take the text from `## Real-data effect (diff_reports output, pasted)` to the next `## ` heading, drop `OPENER ... CLOSER` comments, and require a line matching the F3 TOTAL format. Otherwise add `05 Real-data effect has no diff_reports TOTAL line (<sha7> changes <files>; item 070)` (06 the same). [design from F3-F5, F14-F18]" [out]
work/070/02-improvements.md:12 restored-prefix-changed: '2. **Tie the "filled" test to diff_reports\' real output, not to a copy of its format.** The TOTAL line is built in one f-string (scripts/diff_reports.py:289-292). If check_pipeline only copies a regex of it, any later wording change to diff_reports makes every filled field INCOMPLETE, or lets a loose regex pass text that diff_reports never printed. Add one test: write two tiny report dirs (one JSON key changed, one unchanged), call `diff_reports.diff(...)`, take the TOTAL line from its lines, and assert that check_pipeline\'s matcher accepts it. Do the same for the no-change case. Keep the section rule (01 F5: only text between the field heading and the next `## ` outside a ``` fence, with `` dropped). Being fence-aware is cheap. diff_reports\' change lines start with a JSON key path (`{path}: a -> b`, diff_reports.py:105), so a pasted line could in theory begin with `## `. UNVERIFIED whether any real summary.json key does.' [out] -> '2. **Tie the "filled" test to diff_reports\' real output, not to a copy of its format.** The TOTAL line is built in one f-string (scripts/diff_reports.py:289-292). If check_pipeline only copies a regex of it, any later wording change to diff_reports makes every filled field INCOMPLETE, or lets a loose regex pass text that diff_reports never printed. Add one test: write two tiny report dirs (one JSON key changed, one unchanged), call `diff_reports.diff(...)`, take the TOTAL line from its lines, and assert that check_pipeline\'s matcher accepts it. Do the same for the no-change case. Keep the section rule (01 F5: only text between the field heading and the next `## ` outside a ``` fence, with `OPENER CLOSER` dropped). Being fence-aware is cheap. diff_reports\' change lines start with a JSON key path (`{path}: a -> b`, diff_reports.py:105), so a pasted line could in theory begin with `## `. UNVERIFIED whether any real summary.json key does.' [out]
work/070/03-handoff.md:107 restored-prefix-changed: '| 2 | **`_field_gap(text)`** → None when filled, else a reason string. (1) Drop `` (re.S). (2) Track ``` fences from the top of the file (a line whose lstrip starts with ``` toggles). Find the first line outside a fence whose rstrip equals `## ` + REAL_DATA_FIELD; none → `"has no \'## Real-data effect (diff_reports output, pasted)\' section"`. (3) Walk the following lines, still tracking fences. Outside a fence, a line starting with `## ` ends the section. (4) If EOF is reached inside an open fence → `"Real-data effect has an unclosed ``` fence"`. (5) Filled iff some section line `.strip()` fullmatches TOTAL_LINE (inside or outside fences); otherwise `"Real-data effect has no diff_reports TOTAL line"`. | 05/06 text (working tree) | None or reason | T1, T2, T4, T5, T10, T12 | On the 4 real sections (067/05 L144-390, 067/06 L124-158, 068/05 L94-138, 068/06 L85-161): TOTAL found in 4 of 4, all inside closed fences; no `## ` inside any of them. A file-wide search would also hit 067/05 L116 (outside the section, in fence L92-119); the section rule excludes it. |' [out] -> '| 2 | **`_field_gap(text)`** → None when filled, else a reason string. (1) Drop `OPENER ... CLOSER` (re.S). (2) Track ``` fences from the top of the file (a line whose lstrip starts with ``` toggles). Find the first line outside a fence whose rstrip equals `## ` + REAL_DATA_FIELD; none → `"has no \'## Real-data effect (diff_reports output, pasted)\' section"`. (3) Walk the following lines, still tracking fences. Outside a fence, a line starting with `## ` ends the section. (4) If EOF is reached inside an open fence → `"Real-data effect has an unclosed ``` fence"`. (5) Filled iff some section line `.strip()` fullmatches TOTAL_LINE (inside or outside fences); otherwise `"Real-data effect has no diff_reports TOTAL line"`. | 05/06 text (working tree) | None or reason | T1, T2, T4, T5, T10, T12 | On the 4 real sections (067/05 L144-390, 067/06 L124-158, 068/05 L94-138, 068/06 L85-161): TOTAL found in 4 of 4, all inside closed fences; no `## ` inside any of them. A file-wide search would also hit 067/05 L116 (outside the section, in fence L92-119); the section rule excludes it. |' [out]
work/070/05-build-report.md:179 restored-prefix-changed: '- T22 `test_t22_total_line_inside_a_comment_does_not_count` (found by problem 3): with each mutation now changing one thing, "comments kept" on its own survived (27 passed). T2\'s comment holds no full TOTAL line, so fullmatch rejects it whether or not the comment is stripped. T22 puts a whole TOTAL line inside `` and expects the same INCOMPLETE entry and exit 1.' [out] -> '- T22 `test_t22_total_line_inside_a_comment_does_not_count` (found by problem 3): with each mutation now changing one thing, "comments kept" on its own survived (27 passed). T2\'s comment holds no full TOTAL line, so fullmatch rejects it whether or not the comment is stripped. T22 puts a whole TOTAL line inside `OPENER ... CLOSER` and expects the same INCOMPLETE entry and exit 1.' [out]
work/070/05-build-report.md:206 restored-prefix-changed: '- comments kept (alone): `re.sub(r"", "", text, flags=re.S).splitlines()` became `text.splitlines()`. The match was kept.' [out] -> '- comments kept (alone): `re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S).splitlines()` became `text.splitlines()`. The match was kept.' [out]
work/071/01-research.md:28 restored-prefix-changed: "15. The template's verdict line is `Verdict: PASS | FAIL (round <n>; earlier rounds: <verdicts>)`, followed by the comment `` [templates/verification.md:2-3]. Under the template, line 2 is the latest round." [out] -> "15. The template's verdict line is `Verdict: PASS | FAIL (round <n>; earlier rounds: <verdicts>)`, followed by the comment `OPENER On every re-verification, update this line first: it must show the latest round. CLOSER` [templates/verification.md:2-3]. Under the template, line 2 is the latest round." [out]
work/071/03-handoff.md:120 restored-prefix-changed: 'i3_verdict: `text = re.sub(r"", "", text, flags=re.S)`. Then, for each line: a fence line toggles the fence and is skipped, and lines inside a fence are skipped. The first line with `line.startswith("Verdict:")` sets verdict to `VERDICT_LINE.match(line)[1]`, or None if it does not match; later Verdict lines are ignored. The first line with `line.startswith("Sent back to:")` sets target to `SENT_BACK_LINE.fullmatch(line)[1]`, or None. A missing file is never read: classify calls the function only when "06" is in `have`.' [out] -> 'i3_verdict: `text = re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S)`. Then, for each line: a fence line toggles the fence and is skipped, and lines inside a fence are skipped. The first line with `line.startswith("Verdict:")` sets verdict to `VERDICT_LINE.match(line)[1]`, or None if it does not match; later Verdict lines are ignored. The first line with `line.startswith("Sent back to:")` sets target to `SENT_BACK_LINE.fullmatch(line)[1]`, or None. A missing file is never read: classify calls the function only when "06" is in `have`.' [out]
work/071/03-handoff.md:148 restored: '' [gone] -> 'OPENER On every round, FAIL too, update these two lines first. Verdict: its first word is PASS or FAIL (bold allowed), then the latest round. Sent back to: I1, I2 or I1 I2 on FAIL, none on PASS. check_pipeline.py reads the first Verdict and Sent back line outside code fences (item 071). CLOSER' [in]
work/071/04-build-plan.md:45 restored-prefix-changed: '     - Read with `encoding="utf-8"`. Drop `` with re.S, then `splitlines()`.' [out] -> '     - Read with `encoding="utf-8"`. Drop `OPENER.*?CLOSER` with re.S, then `splitlines()`.' [out]
work/071/04-build-plan.md:80 restored-prefix-changed: '   - Anchor: the line starting `Verdict: PASS | FAIL (round <n>` and the line after it, ``. Keep the Verdict line as it is.' [out] -> '   - Anchor: the line starting `Verdict: PASS | FAIL (round <n>` and the line after it, `OPENER On every re-verification, update this line first: it must show the latest round. CLOSER`. Keep the Verdict line as it is.' [out]
work/071/05-build-report.md:7 restored-prefix-changed: '  - 1b: new `i3_verdict(path)` directly before `def _is_code`, with the plan\'s docstring. It drops `` (re.S), toggles/skips ``` fences (`line.lstrip().startswith("```")`), and reads the first column-0 `Verdict:` line (`VERDICT_LINE.match`) and the first `Sent back to:` line (`SENT_BACK_LINE.fullmatch`). A seen but unreadable line stays None, and later lines are never read. It stops when both are seen. No walrus, `.match`/`.fullmatch` only (C4).' [out] -> '  - 1b: new `i3_verdict(path)` directly before `def _is_code`, with the plan\'s docstring. It drops `OPENER.*?CLOSER` (re.S), toggles/skips ``` fences (`line.lstrip().startswith("```")`), and reads the first column-0 `Verdict:` line (`VERDICT_LINE.match`) and the first `Sent back to:` line (`SENT_BACK_LINE.fullmatch`). A seen but unreadable line stays None, and later lines are never read. It stops when both are seen. No walrus, `.match`/`.fullmatch` only (C4).' [out]
work/077/01-research.md:36 restored-prefix-changed: '- F20. Both functions drop `` (re.S) and then toggle a fence on any line where `line.lstrip().startswith("```")`: `i3_verdict` at L286-294, `_field_gap` at L677-681 and L689-690. The `i3_verdict` docstring says "``` only (~~~ is not tracked, 0 in 06 files 2026-11-18)". [repo: scripts/check_pipeline.py]' [out] -> '- F20. Both functions drop `OPENER.*?CLOSER` (re.S) and then toggle a fence on any line where `line.lstrip().startswith("```")`: `i3_verdict` at L286-294, `_field_gap` at L677-681 and L689-690. The `i3_verdict` docstring says "``` only (~~~ is not tracked, 0 in 06 files 2026-11-18)". [repo: scripts/check_pipeline.py]' [out]
work/077/01-research.md:46 restored-prefix-changed: '- F30. Order hazard, also not new: comments are stripped before fences are tracked, so a `` on the same line would hide text up to the next `CLOSER` anywhere. CommonMark treats fenced content as literal text, not HTML. In work/*/05 and 06 there is 1 line with both ``` and `` on one line, so it is harmless. Moving comment stripping into the same line pass (outside fences only) would remove the hazard. CommonMark type-2 HTML block: start "line begins with the string ``". [https://spec.commonmark.org/0.31.2/#html-blocks; repo grep; repo scripts/check_pipeline.py L286, L677]' [out] -> '- F30. Order hazard, also not new: comments are stripped before fences are tracked, so a `OPENER` inside a fence with no `CLOSER` on the same line would hide text up to the next `CLOSER` anywhere. CommonMark treats fenced content as literal text, not HTML. In work/*/05 and 06 there is 1 line with both ``` and `OPENER`: work/071/05 L7, inline code that holds `OPENER.*?CLOSER` on one line, so it is harmless. Moving comment stripping into the same line pass (outside fences only) would remove the hazard. CommonMark type-2 HTML block: start "line begins with the string `OPENER`", end "line contains the string `CLOSER`". [https://spec.commonmark.org/0.31.2/#html-blocks; repo grep; repo scripts/check_pipeline.py L286, L677]' [out]
work/077/02-improvements.md:14 restored-prefix-changed: '3. **Points 4 and 5: build them on primitives that already exist in the file.** (a) Point 4: add a helper `_md_lines(text) -> (list[(line, state)], open_at_end)`, with state `out | mark | in`. It strips comments exactly as today (`re.sub(r"", "", text, flags=re.S)` first, so no current result moves). It opens a fence on `^ {0,3}(`{3,}|~{3,})(.*)$` (backtick info string has no backtick) and closes it on `^ {0,3}(C{n,})[ \\t]*$`, where C is the opener\'s character and n its length. These are CommonMark 0.31.2 §4.5 as R1 cited (F22-F24) [https://spec.commonmark.org/0.31.2/#fenced-code-blocks]. `i3_verdict` skips `mark` and `in` lines. `_field_gap` uses `out` for heading/`## ` tests, keeps all lines in the section, and keeps its own "unclosed fence fails" on top (item 070, F25). R1 measured 0 current files that the strict rules change (F28: 548 fence lines, 0 with info strings, 0 indented 4+, 0 `~~~`/````). (b) Point 5: use one `git ls-tree -r --name-only --full-tree HEAD -- work/` (the call `open_branches` already makes at L531, plus `--full-tree`, see hole H5) and flag working-tree step files (STEP_FILE, L227) that are absent from it *and* have no `| <agent> | <ID> |` line (the same regex as `incomplete()` L391). This gives one rule for untracked and staged-new files with no porcelain codes and no `-uall` [https://git-scm.com/docs/git-ls-tree; R1 F34-F36]. With exit 1, nothing new goes red for items 041 and later, because `incomplete()` already exits 1 on the same missing log line (F33). For older items, a new uncommitted step file is itself a re-opened completed item, so loud is correct. `_item` writes log lines by default (`logged=True`, tests/test_pipeline_check.py L20, L39-45), so existing git fixtures stay quiet.' [out] -> '3. **Points 4 and 5: build them on primitives that already exist in the file.** (a) Point 4: add a helper `_md_lines(text) -> (list[(line, state)], open_at_end)`, with state `out | mark | in`. It strips comments exactly as today (`re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S)` first, so no current result moves). It opens a fence on `^ {0,3}(`{3,}|~{3,})(.*)$` (backtick info string has no backtick) and closes it on `^ {0,3}(C{n,})[ \\t]*$`, where C is the opener\'s character and n its length. These are CommonMark 0.31.2 §4.5 as R1 cited (F22-F24) [https://spec.commonmark.org/0.31.2/#fenced-code-blocks]. `i3_verdict` skips `mark` and `in` lines. `_field_gap` uses `out` for heading/`## ` tests, keeps all lines in the section, and keeps its own "unclosed fence fails" on top (item 070, F25). R1 measured 0 current files that the strict rules change (F28: 548 fence lines, 0 with info strings, 0 indented 4+, 0 `~~~`/````). (b) Point 5: use one `git ls-tree -r --name-only --full-tree HEAD -- work/` (the call `open_branches` already makes at L531, plus `--full-tree`, see hole H5) and flag working-tree step files (STEP_FILE, L227) that are absent from it *and* have no `| <agent> | <ID> |` line (the same regex as `incomplete()` L391). This gives one rule for untracked and staged-new files with no porcelain codes and no `-uall` [https://git-scm.com/docs/git-ls-tree; R1 F34-F36]. With exit 1, nothing new goes red for items 041 and later, because `incomplete()` already exits 1 on the same missing log line (F33). For older items, a new uncommitted step file is itself a re-opened completed item, so loud is correct. `_item` writes log lines by default (`logged=True`, tests/test_pipeline_check.py L20, L39-45), so existing git fixtures stay quiet.' [out]
work/077/03-handoff.md:28 restored-prefix-changed: '| 01 F20: both functions strip `` with re.S, then toggle on `lstrip().startswith("```")`. The i3_verdict docstring says "``` only" | L284-294, L677-681, L689-690 | VERIFIED | - |' [out] -> '| 01 F20: both functions strip `OPENER.*?CLOSER` with re.S, then toggle on `lstrip().startswith("```")`. The i3_verdict docstring says "``` only" | L284-294, L677-681, L689-690 | VERIFIED | - |' [out]
work/077/03-handoff.md:38 restored-prefix-changed: '| 01 F30: comments are stripped before fences are tracked. 1 line has both ``` and `` | VERIFIED | - |' [out] -> '| 01 F30: comments are stripped before fences are tracked. 1 line has both ``` and `OPENER` (071/05 L7, inline, harmless). Type-2 HTML block start/end | Grep: 1 hit, 071/05 L7. §4.6 (fetched): start `OPENER`, end a line containing `CLOSER` | VERIFIED | - |' [out]
work/077/03-handoff.md:72 restored: '| 02 AGAINST 1: strict fence rules go past the request. A tab counts as 4 columns, so a tab-indented ``` is not a fence (UNVERIFIED in 02). 9 comment openers in 8 files. 0 fence lines in templates/. Keep strip-first | CommonMark §2.2 (fetched): tabs behave "with a tab stop of 4 characters". Grep `' [out] -> '| 02 AGAINST 1: strict fence rules go past the request. A tab counts as 4 columns, so a tab-indented ``` is not a fence (UNVERIFIED in 02). 9 comment openers in 8 files. 0 fence lines in templates/. Keep strip-first | CommonMark §2.2 (fetched): tabs behave "with a tab stop of 4 characters". Grep `OPENER` on 05/06: 9 in 8 files. Grep `^\\s*```` in templates/: 0 | UNSUPPORTED in 02 (tab part) | Now sourced (§2.2), so kept: ` {0,3}` with literal spaces, never `\\s`. The counts are VERIFIED |' [out]
work/077/03-handoff.md:73 restored: '' [gone] -> '| 02 AGAINST 2: point 5 overlaps INCOMPLETE and misses a modified tracked round-2 06 | derived from F33, F38(b) | VERIFIED | - |' [out]
work/077/03-handoff.md:74 restored: '' [gone] -> '| 02 AGAINST 3: five changes in one RULE_PATHS file between 076 and 079. T8 output changes | L215. brief L3. F11 (corrected above) | VERIFIED | - |' [out]
work/077/03-handoff.md:75 restored: '' [gone] -> '| 02 Languages: N/A, as for 071 (log L8) and 079 (log L7) | logs/research/2026-11-18.md L8. logs/research/2026-11-19.md L7 | VERIFIED | - |' [out]
work/077/03-handoff.md:76 restored: '' [gone] -> '| 02 H1: pin each clause as one contiguous string | as FOR 1 | VERIFIED | - |' [out]
work/077/03-handoff.md:77 restored: '' [gone] -> "| 02 H2: a SKIPPED branch item returns before the I3 FAIL check, so one item gets at most one BRANCH line | L344-362. L567-572 (062's RESEARCH CODE merge adds to `skipped` after classify) | WRONG | Correct: classify alone gives one status, but L567-572 can add a RESEARCH CODE `skipped` entry for an item whose classify status was A1 FAIL (a RESEARCH ONLY item with 01 02 03 07, last A1 FAIL, plus branch code). It would then get both lines. Rule (map step 2): an item in the final `skipped` list is never printed as BRANCH FAIL (SKIPPED wins, as on HEAD L867-868). I3 FAIL cannot meet it, because RESEARCH ONLY never needs 06 (L175, L363) |" [out]
work/077/03-handoff.md:78 restored: '' [gone] -> '| 02 H3: the point-3 detail uses the same readers (first Verdict line, template L2/L4) | templates/verification.md L2, L4. L364 | VERIFIED | - |' [out]
work/077/03-handoff.md:79 restored: '' [gone] -> "| 02 H4: literal ` {0,3}`, same char, at least the length, only spaces/tabs after, keep `_field_gap`'s unclosed failure, update both docstrings | §4.5, §2.2 (fetched). L283-285, L674-676 | VERIFIED | - |" [out]
work/077/03-handoff.md:80 restored: '' [gone] -> '| 02 H5: `ls-tree` paths are relative to the cwd unless `--full-name`/`--full-tree`. Pass `--full-tree` so a subdirectory run cannot flag every file | git-ls-tree (fetched) quotes both options. check_pipeline.py L488-491 | WRONG (hazard cannot occur) | The doc quote is right, but the hazard cannot happen: `_git` refuses to run git unless cwd == repo top (L490). No flag is needed (FOR 3b fix) |' [out]
work/077/03-handoff.md:81 restored: '' [gone] -> '| 02 H6: staged-not-committed counts as not in HEAD. F38 (a)-(c) stay gaps | git-status `A` = "added to index". F38 | VERIFIED | - |' [out]
work/077/03-handoff.md:82 restored: '' [gone] -> "| 02 H7: re-read line numbers on top of 076's build. Point 5 must not call `_walk` | brief L3. work/079/02 | VERIFIED | - |" [out]
work/077/03-handoff.md:84 restored: '' [gone] -> '**Totals:** 74 rows checked → **64 VERIFIED as-is**, **10 fixed**, **0 removed**' [out]
work/077/03-handoff.md:85 restored: '' [gone] -> '(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)' [out]
work/077/03-handoff.md:87 restored: '' [gone] -> '## Removed claims' [out]
work/077/03-handoff.md:88 restored: '' [gone] -> 'None. Every WRONG or UNSUPPORTED row was kept with a correction or a new source (see the Fix column).' [out]
work/077/03-handoff.md:90 restored: '' [gone] -> '## Implementation map' [out]
work/077/03-handoff.md:91 restored: '' [gone] -> "Scope FULL, EFFICIENCY. Files: scripts/check_pipeline.py, tests/test_pipeline_check.py, tests/test_real_data_field.py. No .claude/ or templates/ text changes (point 1 changes only the test; point 3 option B keeps run-item L18 as written). Nothing in ccbot/, config/, data/ or reports/ changes, and nothing connects to a brokerage. scripts/check_pipeline.py is in RULE_PATHS (L215), so the person must OK it in PR review. Build on top of 076's commit (brief L3) and re-read every line number there. 079 is built after 077 and changes `_walk`. Nothing here calls or changes `_walk`." [out]
work/077/03-handoff.md:93 restored: '' [gone] -> '### Decisions' [out]
work/077/03-handoff.md:94 restored: '' [gone] -> "- **D1 (point 1).** Add one contiguous string per file to t23's `must` lists. Keep every existing string. 0 new ids." [out]
work/077/03-handoff.md:95 restored: '' [gone] -> "- **D2 (point 2).** `BRANCH FAIL: <item> (<ref>: <status>; <detail>)` for status I3 FAIL or A1 FAIL from the same `classify(d, today)` call. Exit code unchanged (038 precedent, docstring L63-65). Nothing is printed when there are none (as BRANCH SKIPPED). An item that ends in the branch's `skipped` list (classify SKIPPED or 062's RESEARCH CODE merge) is not printed as BRANCH FAIL (H2 fix)." [out]
work/077/03-handoff.md:96 restored: '' [gone] -> '- **D3 (point 3).** Option B as a classify detail. Status stays `I3 FAIL` (exit 1). `_open_at` keeps calling the item closed. One A1 reader `_a1_results(text)` (the L370/L590 regex) is used by classify, `_open_at` and the new check, so "closed" means the same in both views: a 07 whose `A1 result:` lines exist and whose last one is not FAIL.' [out]
work/077/03-handoff.md:97 restored: '' [gone] -> '- **D4 (point 4).** Helper `_md_lines(text)` with CommonMark 0.31.2 §4.5 fences (backtick or tilde, at least 3, opener and closer indented 0-3 literal spaces, closer the same char with at least the opener\'s length and only spaces/tabs after, backtick info string with no backtick). Strip-first comment order kept. Containers (F29) and the comment/fence order (F30) are written as known gaps. The `_field_gap` message text "unclosed ``` fence" is kept unchanged (the t12 `unclosed` id pins it).' [out]
work/077/03-handoff.md:98 restored: '' [gone] -> '- **D5 (point 5).** `UNCOMMITTED STEP:` for every step file 01-06 in the working tree that is not in `git ls-tree -r --name-only HEAD -- work/` and has no `| <agent> | <ID> |` log line. All item numbers. Exit 1. `not checked (no git)` without git. A failing ls-tree is reported and gives exit 1, never `none`. INCOMPLETE text unchanged, and classify still counts the file.' [out]
work/077/03-handoff.md:100 restored: '' [gone] -> '| Step | Change | Inputs | Outputs | How we check it | Feasibility |' [out]
work/077/03-handoff.md:101 restored: '' [gone] -> '|---|---|---|---|---|---|' [out]
work/077/03-handoff.md:102 restored: '' [gone] -> '| 1 | tests/test_real_data_field.py t23 (L157-161): append to the i3 `must` list `"never use the head run made for 05, whoever made it (I2 or the orchestrator), even if the same-inputs check passes;"`, and to the run-item list `"never give I3 the head run made for 05, even when the same-inputs check passes,"` | the two rule files | test | `pytest -q tests/test_real_data_field.py -k t23` 3 passed. Mutations in a scratch copy: i3 `, even if the same-inputs check passes;` -> `, unless the same-inputs check passes;` fails t23[i3]. `never use` -> `you may use` fails t23[i3]. run-item `even when` -> `unless` and `never give` -> `you may give` each fail t23[run-item] | i3 string: 1 of 1 occurrence (Grep, i3-verifier.md L13). run-item string: 1 of 1 (run-item.md L20). 2026-11-19 tree. I2 re-greps on 076\'s build |' [out]
work/077/03-handoff.md:103 restored: '' [gone] -> '| 2 | check_pipeline.py `open_branches`: in the per-item loop (L559-561) also collect `(item, status, detail)` when status is "I3 FAIL" or "A1 FAIL". After the 062 merge (L567-572), drop any whose item is in `skipped`. Return it as `"failed"`. `main`: after the BRANCH SKIPPED loop (L913-915) print `BRANCH FAIL: {item} ({ref}: {status}; {detail})` per entry. Exit expression (L935) unchanged. Docstring: remove gap (x) (L51-52), add a `BRANCH FAIL` entry after BRANCH SKIPPED (L63-65): "an item the open branch changes is I3 FAIL or A1 FAIL by the rules above, using the branch\'s own files (item 077). Listed for A1; exit code unchanged, since the branch is not part of HEAD. An item that is BRANCH SKIPPED is not also listed here. A branch file git cannot show is read as empty, so its I3 FAIL is not listed." | branch tip files | `BRANCH FAIL:` lines | New git tests (`_branch_adds` gains `bodies=None`, a dict file -> text, default as today): BF1 branch `i3fail`, item 181, ALL[:6], 06 `Verdict: FAIL (round 1)\\nSent back to: I2\\nx\\n` gives `BRANCH FAIL: 181 (origin/i3fail: I3 FAIL; FULL; sent back to I2, needs a later PASS round in 06 (item 071))` and exit 0. BF2 branch `a1fail`, item 182, ALL, 07 `x\\nA1 result: FAIL (test)\\n` gives `BRANCH FAIL: 182 (origin/a1fail: A1 FAIL; FULL; sent back, needs a later A1 PASS line (item 042))`, exit 0. BF3 branch `rofail`, item 183 with request `# Work item 183\\nScope: RESEARCH ONLY\\nDate: 2026-10-31\\n`, files 01 02 03 07 (07 `x\\nA1 result: FAIL (test)\\n`) and `extra=("ccbot/x.py",)`, gives `BRANCH SKIPPED: 183 (` and no `BRANCH FAIL: 183`. The existing L293 test also asserts `"BRANCH FAIL: 060" not in out` and `"BRANCH FAIL: 040" not in out`. T8 (L1643) keeps passing and adds `"BRANCH FAIL: 177 (origin/fix: I3 FAIL; " in out`. Mutations: keep only SKIPPED fails BF1 and BF2. Exit 1 on BRANCH FAIL fails BF1 (`code == 0`). Dropping the `skipped` filter fails BF3 | Fixtures: 1 line each in BF1/BF2/T8, 0 in BF3 and for 040/060. Live: I2 pastes the real-tree `BRANCH FAIL:` lines (count, or "0 lines") before and after; exit code must be the same |' [out]
work/077/03-handoff.md:104 restored: '' [gone] -> '| 3 | check_pipeline.py: add `_a1_results(text)` = `re.findall(r"^A1 result:\\s*(\\w+)", text, re.M)` and use it at L370 and L590. In classify\'s I3 FAIL branch (L365-367), before the return: read 07 if it exists. If `a1 and a1[-1].upper() != "FAIL"`, return `"I3 FAIL", f"{scope}; {where}; 06 FAIL after A1 PASS in 07: a follow-up to a completed item is a new item (run-item, items 053, 077){extra}"`. Otherwise use the old detail. Docstring: replace gap (w) (L49-51) with the rule: "a 06 FAIL with a 07 whose last A1 line is not FAIL is I3 FAIL with that detail; _open_at (053) still treats the item as closed, so a code commit for it is an UNTRACKED CHANGE. Both report an error (item 077). PRE_A1_LINE and LEGACY items keep the old detail." | 06, 07 | status line | New test T-P3: `_item(tmp, "180", ALL, verdict="FAIL")` (default a1 PASS) gives `180: I3 FAIL (FULL; sent back to I2; 06 FAIL after A1 PASS in 07: a follow-up to a completed item is a new item (run-item, items 053, 077))`, `I3 FAIL: 180`, exit 1, and `needs a later PASS round` does not appear on 180\'s line. T5 (L1607) and T6 (L1615) keep the old detail unchanged. The existing `_open_at` (053) tests stay green. Mutation: drop the A1-PASS branch fails T-P3 | 0 of 75 items with a 06 have a first Verdict FAIL today (Grep, F18), so 0 real lines change. Fixture: 1 (T-P3) |' [out]
work/077/03-handoff.md:105 restored-prefix-changed: "` on its line hides text to the next `CLOSER` | 05/06 text | (verdict, target); field gap | New T4 ids (`test_i3_verdict_reader`): `tilde`, `longer`, `4-space`, `tab`, `info` (Self-check rows 4-8). New t12 ids: `tilde`, `longer`, `4-space`, `info` (rows 9-12). Old ids unchanged. Mutations: closer accepts any length of the char (fails T4 `longer`, t12 `longer`). `~` removed from FENCE_OPEN (fails T4 `tilde`, t12 `tilde`). `lstrip()` instead of ` {0,3}` (fails T4 `4-space` and `tab`, t12 `4-space`). `\\s{0,3}` instead of ` {0,3}` (fails T4 `tab`). Close allowed with trailing text (fails T4 `info`, t12 `info`). `i3_verdict` keeps its old loop (fails the new T4 ids). `_field_gap` keeps its old loop (fails the new t12 ids). Also: I2 diffs the full `check_pipeline.py` output on the real tree before and after this step and pastes it in 05. It must be identical | 548 fence lines in 75 work/*/05 and 06 files (Grep 2026-11-19, every file even). 0 with text after the backticks, 0 indented 4+ spaces, 0 tab-indented, 0 starting with `~~~` or ````. So 0 of 75 files change result. I2's before/after diff is the run proof |" [out] -> '| 4 | check_pipeline.py: add `FENCE_OPEN = re.compile(r" {0,3}(`{3,}\\|~{3,})(.*)")` (`.fullmatch`) and `_md_lines(text)` (exact rule below). `i3_verdict` reads only `out` lines. `_field_gap` finds the heading and the ending `## ` on `out` lines, keeps every line in the section, and returns the unclosed message only in its for-else when the open-at-end flag is True. Update the i3_verdict and _field_gap docstrings and module docstring L133 ("``` fences" -> "code fences (``` or ~~~, CommonMark 0.31.2 §4.5)"). Drop the dated count "(0 in 06 files 2026-11-18)" (071 P4). Add known gaps: fences inside list items or blockquotes are read line by line; comments are dropped before fences are tracked, so a `` on its line hides text to the next `CLOSER` | 05/06 text | (verdict, target); field gap | New T4 ids (`test_i3_verdict_reader`): `tilde`, `longer`, `4-space`, `tab`, `info` (Self-check rows 4-8). New t12 ids: `tilde`, `longer`, `4-space`, `info` (rows 9-12). Old ids unchanged. Mutations: closer accepts any length of the char (fails T4 `longer`, t12 `longer`). `~` removed from FENCE_OPEN (fails T4 `tilde`, t12 `tilde`). `lstrip()` instead of ` {0,3}` (fails T4 `4-space` and `tab`, t12 `4-space`). `\\s{0,3}` instead of ` {0,3}` (fails T4 `tab`). Close allowed with trailing text (fails T4 `info`, t12 `info`). `i3_verdict` keeps its old loop (fails the new T4 ids). `_field_gap` keeps its old loop (fails the new t12 ids). Also: I2 diffs the full `check_pipeline.py` output on the real tree before and after this step and pastes it in 05. It must be identical | 548 fence lines in 75 work/*/05 and 06 files (Grep 2026-11-19, every file even). 0 with text after the backticks, 0 indented 4+ spaces, 0 tab-indented, 0 starting with `~~~` or ````. So 0 of 75 files change result. I2\'s before/after diff is the run proof |' [out]
work/077/03-handoff.md:110 restored-prefix-changed: '`_md_lines(text)` returns `(rows, open_at_end)`. `rows` is one `(line, state)` per line of `re.sub(r"", "", text, flags=re.S).splitlines()`, with state `out`, `mark` (an opening or closing fence line) or `in`. Outside a fence, a line is an opener if `FENCE_OPEN.fullmatch(line)` matches and not (the char is a backtick and group 2 contains a backtick). The fence\'s char and length (`len(m[1])`) are kept. Inside a fence, a line is the closer if it fully matches ` {0,3}C{n,}[ \\t]*`, where C is the char (escaped) and n the opener\'s length. Every other line inside is `in`. `open_at_end` is True when a fence is open after the last line. Python 3.10 syntax only (no possessive quantifiers).' [out] -> '`_md_lines(text)` returns `(rows, open_at_end)`. `rows` is one `(line, state)` per line of `re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S).splitlines()`, with state `out`, `mark` (an opening or closing fence line) or `in`. Outside a fence, a line is an opener if `FENCE_OPEN.fullmatch(line)` matches and not (the char is a backtick and group 2 contains a backtick). The fence\'s char and length (`len(m[1])`) are kept. Inside a fence, a line is the closer if it fully matches ` {0,3}C{n,}[ \\t]*`, where C is the char (escaped) and n the opener\'s length. Every other line inside is `in`. `open_at_end` is True when a fence is open after the last line. Python 3.10 syntax only (no possessive quantifiers).' [out]
work/077/04-build-plan.md:41 restored-prefix-changed: '     - Module docstring, REAL-DATA FIELD entry: "lines inside ``` fences are read" becomes "lines inside code fences (``` or ~~~, CommonMark 0.31.2 §4.5) are read". Add known gaps: "fences inside list items or blockquotes are read line by line; comments are dropped before fences are tracked, so a `` on its line hides text to the next `CLOSER`".' [out] -> '     - Module docstring, REAL-DATA FIELD entry: "lines inside ``` fences are read" becomes "lines inside code fences (``` or ~~~, CommonMark 0.31.2 §4.5) are read". Add known gaps: "fences inside list items or blockquotes are read line by line; comments are dropped before fences are tracked, so a `OPENER` inside a fence with no `CLOSER` on its line hides text to the next `CLOSER`".' [out]
work/077/07-audit-task.md:8 restored-prefix-changed: '4. Known gaps accepted in 04 and still open: (a) a PRE_A1_LINE/LEGACY item with 06 FAIL and no A1 PASS keeps the old detail while `_open_at` calls it closed (0 items); (b) a branch file `git show` cannot read is empty, so its I3 FAIL is not listed (test DROPPED, docstring gap); (c) fences inside list items/blockquotes are read line by line, and a `` hides text; (d) UNCOMMITTED STEP gaps (a)-(c) in the docstring. Decide whether any needs an item.' [out] -> '4. Known gaps accepted in 04 and still open: (a) a PRE_A1_LINE/LEGACY item with 06 FAIL and no A1 PASS keeps the old detail while `_open_at` calls it closed (0 items); (b) a branch file `git show` cannot read is empty, so its I3 FAIL is not listed (test DROPPED, docstring gap); (c) fences inside list items/blockquotes are read line by line, and a `OPENER` inside a fence with no `CLOSER` hides text; (d) UNCOMMITTED STEP gaps (a)-(c) in the docstring. Decide whether any needs an item.' [out]
work/082/02-improvements.md:64 restored-prefix-changed: '- H2 (one line): exactly one column-0 `Suite: ` line outside fences and comments. In 05 prose, write the label inline in backticks, never at column 0, or it counts as a second line (loud, INCOMPLETE). Make the template placeholder a real line (not in ``), so an unfilled one fails the compare.' [out] -> '- H2 (one line): exactly one column-0 `Suite: ` line outside fences and comments. In 05 prose, write the label inline in backticks, never at column 0, or it counts as a second line (loud, INCOMPLETE). Make the template placeholder a real line (not in `OPENER CLOSER`), so an unfilled one fails the compare.' [out]
work/082/06-verification.md:55 restored-prefix-changed: "'' []" [in] -> "'OPENER Suite: 9 CLOSER' []" [in]
work/090/06-verification.md:109 restored-prefix-changed: '  - A 03 with `` and then `Status: READY (was BLOCKED)` reads READY. `--log R1` is refused with `no longer says BLOCKED (READY)`.' [out] -> '  - A 03 with `OPENER Status: BLOCKED CLOSER` and then `Status: READY (was BLOCKED)` reads READY. `--log R1` is refused with `no longer says BLOCKED (READY)`.' [out]
work/091/04-build-plan.md:18 restored-prefix-changed: '- **Comments shift rows.** `_md_lines` removes `` with re.S before splitting (scripts/check_pipeline.py L451). A comment that spans lines therefore removes rows. → change 2.' [out] -> '- **Comments shift rows.** `_md_lines` removes `OPENER.*?CLOSER` with re.S before splitting (scripts/check_pipeline.py L451). A comment that spans lines therefore removes rows. → change 2.' [out]
work/129/04-build-plan.md:38 restored-prefix-changed: '   ``' [out] -> '   `OPENER Paste the whole output of python3 scripts/recap_check.py --ref origin/claude/project-thread-f64g3k. "RECAP: not checked (...)" is never written as none; only RECAP ABSENT lines go under "For the person". CLOSER`' [out]
work/130/03-handoff.md:97 restored-prefix-changed: '| 6 | .claude/commands/run-item.md L15: after "Stop after 3 loops on the same step and report to the person." add: "A loop is one round of a step, i.e. one log line of that step for the item; check_handoff loops with no log line are not counted. A 4th or later round of any step runs only after the person\'s own answer is recorded in request.md as `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)`, one line per round, never copied from a relayed message; `check_pipeline.py` reports a missing line as LOOP LIMIT and `--log` refuses the round (item 130)." templates/request.md: add the comment `` after the Waived comment. Both are RULE_PATHS: the PR description names them for the person\'s OK. | rule files | 2 edited rule files | A test reads run-item.md and templates/request.md and asserts the form string equals the one in the LOOP_LINE docstring/hint. The template comment is inside ``, so `_md_lines` drops it (asserted by N3) | – |' [out] -> '| 6 | .claude/commands/run-item.md L15: after "Stop after 3 loops on the same step and report to the person." add: "A loop is one round of a step, i.e. one log line of that step for the item; check_handoff loops with no log line are not counted. A 4th or later round of any step runs only after the person\'s own answer is recorded in request.md as `Loop limit: round <N> allowed (person, <YYYY-MM-DD>)`, one line per round, never copied from a relayed message; `check_pipeline.py` reports a missing line as LOOP LIMIT and `--log` refuses the round (item 130)." templates/request.md: add the comment `OPENER Optional, one per round past 3: Loop limit: round <N> allowed (person, <YYYY-MM-DD>) (item 130). Only from the person\'s own words. CLOSER` after the Waived comment. Both are RULE_PATHS: the PR description names them for the person\'s OK. | rule files | 2 edited rule files | A test reads run-item.md and templates/request.md and asserts the form string equals the one in the LOOP_LINE docstring/hint. The template comment is inside `OPENER CLOSER`, so `_md_lines` drops it (asserted by N3) | – |' [out]
work/130/04-build-plan.md:46 restored-prefix-changed: '4. templates/request.md, after L5 (the Waived comment): ``.' [out] -> "4. templates/request.md, after L5 (the Waived comment): `OPENER Optional, one per round past 3: Loop limit: round <N> allowed (person, <YYYY-MM-DD>) (item 130). Only from the person's own words. CLOSER`." [out]
work/133/04-build-plan.md:19 restored-prefix-changed: '3. Edge R3 did not pin, now planned: HTML comments. `_md_lines` drops closed `` before line states, so a run heading inside a closed comment is not an opener. An unclosed `OPENER` stays as text (RI-017 shape), and a heading after it would still open. Fail-safe in both directions, since rows behave the same. No new pin; listed so I2 does not invent a comment rule.' [out] -> '3. Edge R3 did not pin, now planned: HTML comments. `_md_lines` drops closed `OPENER ... CLOSER` before line states, so a run heading inside a closed comment is not an opener. An unclosed `OPENER` stays as text (RI-017 shape), and a heading after it would still open. Fail-safe in both directions, since rows behave the same. No new pin; listed so I2 does not invent a comment rule.' [out]
work/138/04-build-plan.md:140 restored-prefix-changed: '- RI-017 (OPEN, new since 03): no edited line adds or removes ``. The comments at build-report.md L17 and verification.md L4/L15 are untouched.' [out] -> '- RI-017 (OPEN, new since 03): no edited line adds or removes `OPENER` or `CLOSER`. The comments at build-report.md L17 and verification.md L4/L15 are untouched.' [out]
work/138/05-build-report.md:211 restored-prefix-changed: '- RI-017: OPEN, held. No edited line adds or removes ``. The template comment lines are untouched (the diff shows 1 changed line per template).' [out] -> '- RI-017: OPEN, held. No edited line adds or removes `OPENER` or `CLOSER`. The template comment lines are untouched (the diff shows 1 changed line per template).' [out]
work/139/01-research.md:3 restored-prefix-changed: 'How should a test in tests/ detect an unclosed HTML comment (``) in logs/recurring-issues.md, templates/*.md, .claude/agents/*.md and .claude/commands/*.md, and check that every `## RI-` heading in recurring-issues.md is outside a comment? It must pass at the branch head and fail on the 8c9d8b3 copy of recurring-issues.md, naming the file and line 6 (request.md "Done looks like"). This item is about tooling for the rule and log files. It involves no ticker screen and no trade.' [out] -> 'How should a test in tests/ detect an unclosed HTML comment (`OPENER` with no `CLOSER`) in logs/recurring-issues.md, templates/*.md, .claude/agents/*.md and .claude/commands/*.md, and check that every `## RI-` heading in recurring-issues.md is outside a comment? It must pass at the branch head and fail on the 8c9d8b3 copy of recurring-issues.md, naming the file and line 6 (request.md "Done looks like"). This item is about tooling for the rule and log files. It involves no ticker screen and no trade.' [out]
work/139/01-research.md:5 restored: 'Recurring issues read first: RI-017 (this item, OPEN, 1 occurrence) is logs/recurring-issues.md L185-191. RI-008 (Python >= 3.10, L111-116) and RI-012 (substring guessing, L149-152) also apply to the build. In logs/ the only earlier mention of a `' [out] -> 'Recurring issues read first: RI-017 (this item, OPEN, 1 occurrence) is logs/recurring-issues.md L185-191. RI-008 (Python >= 3.10, L111-116) and RI-012 (substring guessing, L149-152) also apply to the build. In logs/ the only earlier mention of a `OPENER` problem is logs/audit/2026-11-19-077.md L81-82: the known gap "an unclosed `OPENER` in a fence", and on that day 0 lines in work/*/05 and 06 had an unclosed opener on the same line.' [out]
work/139/01-research.md:7 restored: '' [gone] -> '## Findings (one claim per line, each with [source URL] or UNVERIFIED)' [out]
work/139/01-research.md:8 restored: '' [gone] -> 'How renderers treat `OPENER` (this is why the person saw an empty page):' [out]
work/139/01-research.md:9 restored-prefix-changed: '`". [https://spec.commonmark.org/0.31.2/]' [out] -> '1. In CommonMark 0.31.2 §4.6, HTML block type 2 starts on a "line [that] begins with the string `OPENER`". It ends at a "line [that] contains the string `CLOSER`". [https://spec.commonmark.org/0.31.2/]' [out]
work/139/01-research.md:14 restored-prefix-changed: '6. Inline raw HTML (GFM 0.29 Raw HTML section): an HTML comment is "``" with restrictions on the text. Comment-like text that does not match the definition is shown as literal text (Examples 645, 646). So a `' [out] -> '6. Inline raw HTML (GFM 0.29 Raw HTML section): an HTML comment is "`OPENER` + text + `CLOSER`" with restrictions on the text. Comment-like text that does not match the definition is shown as literal text (Examples 645, 646). So a `OPENER` in the middle of a line that is never closed shows up as visible text. It hides nothing. Only a line-start `OPENER` (finding 1) hides the rest of the file. [https://gfm.docschina.org/Inlines/Raw HTML.html] (a mirror of the GFM spec; the upstream page fetch was cut off before §6, so the wording was checked on the mirror only)' [out]
work/139/01-research.md:15 restored: '' [gone] -> '7. The CommonMark 0.31.2 inline "HTML comment" definition (§6.6) differs from GFM 0.29\'s. The exact 0.31.2 wording is UNVERIFIED (the fetched spec page ended before §6). This does not change the block-level rule in finding 1.' [out]
work/139/01-research.md:16 restored: '' [gone] -> '8. "Code span backticks have higher precedence than any other inline constructs except HTML tags and autolinks." (GFM Example 354). Whichever construct starts first wins, so a `OPENER` written inside backticks that open earlier is code-span text, not a comment. A line that starts with a backtick is not a type 2 HTML block start (finding 1). [https://gfm.docschina.org/Inlines/Code spans.html] (mirror of GFM spec)' [out]
work/139/01-research.md:17 restored: '' [gone] -> '9. Inside a fenced code block, `OPENER` is literal code. The repo already follows CommonMark §4.5 fences in `scripts/check_pipeline.py::_md_lines` (L739-763, `FENCE_OPEN`). (repo file; spec section cited in its docstring)' [out]
work/139/01-research.md:19 restored: '' [gone] -> 'Python behaviour the checker will rely on:' [out]
work/139/01-research.md:20 restored: '' [gone] -> '10. `re.DOTALL`/`re.S` makes `.` match a newline. Non-greedy `*?` matches "as few characters as possible". `re.finditer` yields non-overlapping matches from left to right. [https://docs.python.org/3/library/re.html]' [out]
work/139/01-research.md:21 restored-prefix-changed: '", "", text, flags=re.S)` (check_pipeline.py L750). An unclosed `' [out] -> '11. `_md_lines` drops comments with `re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S)` (check_pipeline.py L750). An unclosed `OPENER` does not match, so it stays in the text. The removal also deletes the newlines inside a multi-line comment, so line numbers in `_md_lines` rows no longer equal file line numbers. If the new test reuses `_md_lines`, it cannot report "line 6" directly. It has to work from the original text offsets (e.g. `text.count("\\n", 0, m.start()) + 1`). (repo file; regex behaviour per finding 10)' [out]
work/139/01-research.md:22 restored-prefix-changed: '` on its line hides text to the next `CLOSER`". The new test should not inherit this order: it should track fences first. (repo file)' [out] -> '12. check_pipeline.py L357-360 already lists the known gap "comments are dropped before fences are tracked, so a `OPENER` inside a fence with no `CLOSER` on its line hides text to the next `CLOSER`". The new test should not inherit this order: it should track fences first. (repo file)' [out]
work/139/01-research.md:28 restored-prefix-changed: "16. .claude/ has 0 ``. Note that ripgrep skips hidden dirs under a root search, so .claude has to be searched by its own path. The test's glob must also not skip `.claude` (pathlib glob of an explicit path does not). (Grep)" [out] -> "16. .claude/ has 0 `OPENER` and 0 `CLOSER`. Note that ripgrep skips hidden dirs under a root search, so .claude has to be searched by its own path. The test's glob must also not skip `.claude` (pathlib glob of an explicit path does not). (Grep)" [out]
work/139/01-research.md:29 restored: '17. templates/ has 10 `' [out] -> '17. templates/ has 10 `OPENER` openers. 9 are closed on the same line: build-report L17, daily-audit L18, request L2/L5/L6, research-handoff L12/L16, verification L4/L15. 1 is multi-line: daily-audit L3 opens and L6 closes. All 10 are at column 0. (Grep, Read)' [out]
work/139/01-research.md:30 restored-prefix-changed: '` (A1\'s 2026-11-30 fix is present). There are two more literal `` strings, both inside backtick code spans: L187 (`CLOSER` only) and L188 (``). A naive "any `' [out] -> '18. logs/recurring-issues.md at head: L6 `OPENER Entry format:` is closed by L13 `CLOSER` (A1\'s 2026-11-30 fix is present). There are two more literal `OPENER`/`CLOSER` strings, both inside backtick code spans: L187 (`CLOSER` only) and L188 (`OPENER` then `CLOSER`). A naive "any `OPENER` string" scan treats L188 as opened and closed on the same line, so it passes by luck. A prose line that quotes only `` `OPENER` `` would be a false failure unless code spans are excluded or only line-start openers are counted. (Grep, Read)' [out]
work/139/01-research.md:31 restored: '' [gone] -> '19. recurring-issues.md has 18 lines matching `^## RI-`: 17 real entries (RI-001 to RI-017) plus L7 `## RI-<NNN>: <short name>`, which is inside the entry-format comment on purpose. A test that requires "every `## RI-` heading outside a comment" fails on the fixed head file unless the heading pattern is `^## RI-\\d{3}:`, or the template line is excluded by name. (Grep)' [out]
work/139/01-research.md:32 restored-prefix-changed: "'` = 0; closer removed in 5b11308) comes from request.md L9 and logs/audit/2026-11-30.md L113-114. I ran no git command, so whether that copy has any other `" [out] -> '20. The 8c9d8b3 evidence (`grep -c -- \'CLOSER\'` = 0; closer removed in 5b11308) comes from request.md L9 and logs/audit/2026-11-30.md L113-114. I ran no git command, so whether that copy has any other `OPENER` after L6 is UNVERIFIED. Either way, a rule of "closed before the next `OPENER` or end of file" names L6 first.' [out]
work/139/01-research.md:34 restored: '' [gone] -> '## Numbers used (show the math)' [out]
work/139/01-research.md:35 restored: '' [gone] -> '- Files in scope: 1 + 8 + 7 + 2 = 18 (finding 15).' [out]
work/139/01-research.md:36 restored: '' [gone] -> '- Openers in scope at head: 10 (templates) + 1 (recurring-issues L6) + 0 (.claude) = 11 line-start openers, all closed. There is also 1 code-span `OPENER` (recurring-issues L188), giving 12 literal `OPENER` strings.' [out]
work/139/01-research.md:37 restored: '' [gone] -> '- `## RI-` lines: 18 total - 1 template line (L7) = 17 real headings, which matches RI-001..RI-017.' [out]
work/139/01-research.md:38 restored: '' [gone] -> '- Line number from an offset: line = number of "\\n" before the match start + 1. For L6, 5 newlines come before it (L1-L5), so 5 + 1 = 6.' [out]
work/139/01-research.md:40 restored: '' [gone] -> '## Fit for a ~$3k account' [out]
work/139/01-research.md:41 restored: '' [gone] -> 'No effect on trading, capital, assignment, dividends, taxes or liquidity. This is a guardrail on the rule and log files. It keeps the person able to read logs/recurring-issues.md on GitHub, which is where ESCALATED issues are reported (RI file L3-4). No brokerage involved.' [out]
work/139/01-research.md:43 restored: '' [gone] -> '## Open questions' [out]
work/139/01-research.md:44 restored: '' [gone] -> '1. Opener definition, for R2/R3/I1 to choose:' [out]
work/139/01-research.md:45 restored: '' [gone] -> '   - (a) Renderer-faithful: only a line starting with 0-3 spaces then `OPENER`, outside fences, counts (findings 1, 2, 6, 8). An unclosed inline `OPENER` hides nothing.' [out]
work/139/01-research.md:46 restored: '' [gone] -> '   - (b) Stricter: any `OPENER` outside fences and code spans.' [out]
work/139/01-research.md:47 restored: '' [gone] -> '   - The request\'s wording "each `OPENER`" reads like (b). (a) matches the harm. Both pass at head and fail at 8c9d8b3 L6. (b) needs a code-span rule, which is the RI-012 substring risk. In either case, a mutant that drops the code-span or fence handling should be killed.' [out]
work/139/01-research.md:48 restored-prefix-changed: '` (finding 1). Is the strict rule wanted? 0 files at head have a nested opener (finding 17-18), so either rule passes today.' [out] -> '2. The request\'s "closed before the next `OPENER`" is stricter than the renderer: a `OPENER` inside an open comment is just comment text, and the comment ends at the first `CLOSER` (finding 1). Is the strict rule wanted? 0 files at head have a nested opener (finding 17-18), so either rule passes today.' [out]
work/139/02-improvements.md:3 restored-prefix-changed: '- RI-017 (logs/recurring-issues.md L185-191, OPEN, 1 occurrence) is this item. Its guardrail text (L188) says "every `` before the next `' [out] -> '- RI-017 (logs/recurring-issues.md L185-191, OPEN, 1 occurrence) is this item. Its guardrail text (L188) says "every `OPENER` ... has a matching `CLOSER` before the next `OPENER`" and "each `## RI-` heading is outside a comment". 01 findings 18-19 show that the literal wording fails at head in two places: the L188 code-span `OPENER` and the L7 template heading `## RI-<NNN>:`.' [out]
work/139/02-improvements.md:4 restored-prefix-changed: '` on the same line. check_pipeline.py L357-360 still records that gap: `_md_lines` (L743-763) runs `re.sub(r"", "", text, flags=re.S)` before it tracks fences (L750). This is the only earlier repo work on comment parsing. It does the steps in the wrong order for this item (01 finding 12).' [out] -> '- logs/audit/2026-11-19-077.md L81-82 lists the known gap "an unclosed `OPENER` in a fence". A1 scanned the 148 work/*/05 and 06 files and found 0 lines that open a `OPENER` without a `CLOSER` on the same line. check_pipeline.py L357-360 still records that gap: `_md_lines` (L743-763) runs `re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S)` before it tracks fences (L750). This is the only earlier repo work on comment parsing. It does the steps in the wrong order for this item (01 finding 12).' [out]
work/139/02-improvements.md:5 restored: '- RI-012 (L149-152, substring guessing): earlier fixes were sent back for missing negative text-match tests (084, 082, 099). A `' [out] -> '- RI-012 (L149-152, substring guessing): earlier fixes were sent back for missing negative text-match tests (084, 082, 099). A `OPENER` inside a code span (recurring-issues L188) is exactly that kind of embedded-pattern negative.' [out]
work/139/02-improvements.md:6 restored: '' [gone] -> '- RI-008 (L111-116): the code must parse on Python 3.10 and use stdlib only (01 finding 14).' [out]
work/139/02-improvements.md:7 restored: '' [gone] -> '- RI-014 / item 089: `_read` is the single reader, and test_read_census enforces it. A new test that reads files with `open()` directly may break the census. UNVERIFIED whether the census covers tests/. I1 should check.' [out]
work/139/02-improvements.md:8 restored: '' [gone] -> "- Precedent for the language decision: 131 (BUG, fix rests on outside facts about pytest output shapes) did the full search. This item's opener rule rests on outside facts about how CommonMark/GFM renderers treat `OPENER`, so it gets the full search too. In contrast, 132-136 changed only repo text or tests and were N/A." [out]
work/139/02-improvements.md:10 restored: '' [gone] -> '## 3 ways FOR' [out]
work/139/02-improvements.md:11 restored-prefix-changed: '`". With no closer it runs to the end of the document (01 findings 1-3). Three non-English tutorials describe the same harm in the same words. coddy.tech fr: "Tout ce qui suit `' [out] -> '1. **Model the renderer\'s block rule in one state machine, in one pass, on the original text.** CommonMark §4.6 type 2 starts on a line that begins (0-3 spaces) with `OPENER` and ends on the first line that "contains the string `CLOSER`". With no closer it runs to the end of the document (01 findings 1-3). Three non-English tutorials describe the same harm in the same words. coddy.tech fr: "Tout ce qui suit `OPENER` jusqu\'à la fin du fichier disparaît". es and pt say the same (table below). Suggested shape:' [out]
work/139/02-improvements.md:12 restored: '' [gone] -> '   - Outside a comment, track fences and skip fenced lines.' [out]
work/139/02-improvements.md:13 restored: '' [gone] -> '   - Outside fences, a line matching `^ {0,3}OPENER` opens a comment.' [out]
work/139/02-improvements.md:14 restored-prefix-changed: '`". It is not "`CLOSER` after the 4 opener chars". That way `` at the start of a line count as closed on the same line, as the block end condition says.' [out] -> '   - The closer test is "this line (the opener line included) contains `CLOSER`". It is not "`CLOSER` after the 4 opener chars". That way `OPENER>` and `OPENER->` at the start of a line count as closed on the same line, as the block end condition says.' [out]
work/139/02-improvements.md:16 restored: '   - Report `file:line` from a line counter on `_read(path).splitlines()`. Do not use `_md_lines` rows (01 finding 11). The failure message should name the file and line and say how much is hidden, e.g. "logs/recurring-issues.md:6 `' [out] -> '   - Report `file:line` from a line counter on `_read(path).splitlines()`. Do not use `_md_lines` rows (01 finding 11). The failure message should name the file and line and say how much is hidden, e.g. "logs/recurring-issues.md:6 `OPENER` never closed; hides L6-L<end>".' [out]
work/139/02-improvements.md:17 restored: '' [gone] -> "   - Reasoning: this matches the harm (01 finding 6: an inline unclosed `OPENER` hides nothing), avoids the code-span problem without a code-span parser (L188's `OPENER` is mid-line after a backtick, so it is not a line-start opener; 01 finding 8), and passes on all 11 openers at head, which are all at column 0 and closed (01 finding 17-18)." [out]
work/139/02-improvements.md:18 restored-prefix-changed: '` 会关闭注释" (the first `CLOSER` after `` means the author expected nesting, and the outer text will leak. 0 files at head have a nested opener (01 findings 17-18), so the check costs no false failures today. Apply it only to line-start openers inside an open comment, which keeps it renderer-faithful in where it looks.' [out] -> '2. **Keep the request\'s stricter "closed before the next `OPENER`" rule as a second check, because nesting is the opposite failure.** MDN zh-CN and ja: comments cannot nest, and "`OPENER` 之后的第一个 `CLOSER` 会关闭注释" (the first `CLOSER` after `OPENER` closes the comment). coddy.tech fr: with nesting, "le commentaire extérieur se termine trop tôt et la suite déborde sur la page" (the outer comment ends too early and the rest spills onto the page). So a second `OPENER` before the `CLOSER` means the author expected nesting, and the outer text will leak. 0 files at head have a nested opener (01 findings 17-18), so the check costs no false failures today. Apply it only to line-start openers inside an open comment, which keeps it renderer-faithful in where it looks.' [out]
work/139/02-improvements.md:26 restored: '2. **Any regex scanner only approximates a parser, which is the RI-012 risk.** Container blocks are the open hole. talk.commonmark.org thread 4459: "HTML blocks are treated like any other block level element, including that they will interrupt lists". A `- ' [out] -> '2. **Any regex scanner only approximates a parser, which is the RI-012 risk.** Container blocks are the open hole. talk.commonmark.org thread 4459: "HTML blocks are treated like any other block level element, including that they will interrupt lists". A `- OPENER` or `> OPENER` opener hides only to the end of its container (01 finding 3, open question 3). Treating those as openers to end of file over-reports. Ignoring them under-reports. Lines indented 4+ spaces are indented code, not comments, so counting them gives false failures. None of these shapes exists in the 18 files today (01 finding 17), so either choice passes. The risk is a silent wrong answer later. Mitigation: list the not-checked forms in the docstring and pin each with a named test that shows today\'s behaviour (precedent 089, "not-checked forms"). Adding a markdown parser dependency is ruled out by pyproject (01 finding 14).' [out]
work/139/02-improvements.md:27 restored: '' [gone] -> '3. **A second markdown reader in the repo, plus a narrow scope.** `_md_lines` already drops comments with a different (and, for this item, wrong-order) rule (01 findings 11-12). A new scanner in tests/ means two readers that can disagree about the same file. That is the drift RI-014 / item 089 fixed for file reading. The scope also leaves out work/*/*.md and logs/audit/*.md, which the person also reads (01 open question 6). Reasoning: the RI-017 harm happened in an A1-only file. The same dropped-closer edit in a 05/06 file would still go unseen, and `_md_lines` would then also misread verdicts after it (077 gap). Cost of widening: unmeasured (UNVERIFIED how many work/ files have line-start `OPENER`; 077 measured only same-line openers in 05/06). Options: put the scanner in scripts/ (check_pipeline or a small module) so a later item can point `_md_lines` and the work/ files at it, or open a follow-up item. Either way, do not widen 139 silently.' [out]
work/139/02-improvements.md:29 restored: '' [gone] -> '## Findings by language' [out]
work/139/02-improvements.md:30 restored: '' [gone] -> 'Random languages this cycle: French, Portuguese, Italian. The 2026-11-30 R2 lines already used Russian, Dutch, Arabic (131), Hindi (138), German and Korean (137). French, Portuguese, Italian and Turkish were the ones left; three of them were picked.' [out]
work/139/02-improvements.md:31 restored: '' [gone] -> 'Languages: full search. This is a BUG item, but its opener rule rests on outside facts: how CommonMark/GFM renderers treat `OPENER`, nesting, and containers (precedent 131).' [out]
work/139/02-improvements.md:32 restored: '' [gone] -> 'Caveat: the coddy.tech es/fr/pt pages appear to be translations of one source, so they count as one source, not three independent ones.' [out]
work/139/02-improvements.md:34 restored: '' [gone] -> '| Language | For / against / holes found | Source (original URL) | Original quote | English translation |' [out]
work/139/02-improvements.md:35 restored: '' [gone] -> '|---|---|---|---|---|' [out]
work/139/02-improvements.md:36 restored: '' [gone] -> '| English | AGAINST 1 (renderer variance); AGAINST 2 (an HTML block interrupts lists, so container openers are a hole) | https://gitlab.com/gitlab-org/gitlab-foss/issues/409 ; https://talk.commonmark.org/t/html-comment-tags-break-markdown-list-indentation/4459 | "the characters comprising an HTML comment get encoded before being sent to output" ; "HTML blocks are treated like any other block level element, including that they will interrupt lists" | (English original) |' [out]
work/139/02-improvements.md:37 restored-prefix-changed: '` closes). Hole: comment text may not contain `CLOSER` or `--!>` | https://developer.mozilla.org/zh-CN/docs/Web/HTML/Guides/Comments | "注释不能嵌套。换句话说，`` 会关闭注释。" | "Comments cannot be nested. In other words, the first `CLOSER` after `' [out] -> '| Mandarin Chinese | FOR 2 (no nesting; the first `CLOSER` closes). Hole: comment text may not contain `CLOSER` or `--!>` | https://developer.mozilla.org/zh-CN/docs/Web/HTML/Guides/Comments | "注释不能嵌套。换句话说，`OPENER` 之后的第一个 `CLOSER` 会关闭注释。" | "Comments cannot be nested. In other words, the first `CLOSER` after `OPENER` closes the comment." |' [out]
work/139/02-improvements.md:38 restored: '' [gone] -> '| Spanish | FOR 1 (unclosed: everything to end of file disappears); FOR 2 (nesting leaks text) | https://coddy.tech/docs/es/html/comments | "Todo lo que va desde `OPENER` hasta el final del archivo desaparece, y parece que se esfumó media página." ; "el comentario exterior termina antes de tiempo y el resto se cuela en la página." | "Everything from `OPENER` to the end of the file disappears, and it looks like half the page vanished." ; "the outer comment ends early and the rest slips onto the page." |' [out]
work/139/02-improvements.md:39 restored-prefix-changed: '` is a special short form, and the closer search must allow it | https://developer.mozilla.org/ja/docs/Web/HTML/Guides/Comments | "コメントはネスト（入れ子）にすることができません。言い換えれば、`` が、コメントが閉じられたことを意味します。" ; "このテキストは文字列 `>` または `->` で始めることはできません。" | "Comments cannot be nested. In other words, the first `CLOSER` after `' [out] -> '| Japanese | FOR 2 (no nesting). Hole: comment text may not start with `>` or `->`, so `OPENER>` is a special short form, and the closer search must allow it | https://developer.mozilla.org/ja/docs/Web/HTML/Guides/Comments | "コメントはネスト（入れ子）にすることができません。言い換えれば、`OPENER` の後に出現した最初の `CLOSER` が、コメントが閉じられたことを意味します。" ; "このテキストは文字列 `>` または `->` で始めることはできません。" | "Comments cannot be nested. In other words, the first `CLOSER` after `OPENER` means the comment is closed." ; "This text cannot start with the string `>` or `->`." |' [out]
work/139/02-improvements.md:40 restored: '' [gone] -> '| French | FOR 1 and FOR 2 (same wording as es/pt; one source) | https://coddy.tech/docs/fr/html/comments | "Tout ce qui suit `OPENER` jusqu\'à la fin du fichier disparaît, comme si la moitié de la page s\'était volatilisée." ; "le commentaire extérieur se termine trop tôt et la suite déborde sur la page." | "Everything after `OPENER` up to the end of the file disappears, as if half the page had vanished." ; "the outer comment ends too early and the rest spills onto the page." |' [out]
work/139/02-improvements.md:41 restored: '' [gone] -> '| Portuguese | FOR 1: GitHub\'s own docs make hiding content by comment a feature, so a dropped closer fails silently. Also the same unclosed-comment warning (coddy pt) | https://docs.github.com/pt/enterprise-server@3.17/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax ; https://coddy.tech/docs/pt/html/comments | "Você pode dizer GitHub para ocultar o conteúdo do Markdown renderizado colocando o conteúdo em um comentário HTML." ; "Tudo depois de `OPENER` até o fim do arquivo some, e parece que metade da página desapareceu." | "You can tell GitHub to hide content from the rendered Markdown by placing the content in an HTML comment." ; "Everything after `OPENER` up to the end of the file vanishes, and it looks like half the page disappeared." |' [out]
work/139/02-improvements.md:42 restored-prefix-changed: '`" ; "Possiamo racchiudere in un commento anche molte righe" | "the text is enclosed between ``" ; "We can also enclose many lines in a comment" |' [out] -> '| Italian | No for/against beyond the basics: the source covers open/close and multi-line comments only, nothing on unclosed or nested comments (weak result, recorded as found) | https://www.html.it/pag/16031/commenti-in-html/ | "si racchiude il testo tra `OPENER` e `CLOSER`" ; "Possiamo racchiudere in un commento anche molte righe" | "the text is enclosed between `OPENER` and `CLOSER`" ; "We can also enclose many lines in a comment" |' [out]
work/139/02-improvements.md:45 restored: '1. Code-span `' [out] -> '1. Code-span `OPENER` (recurring-issues L188): not a line-start opener. A scanner that matches any `OPENER` reports it as an opener. Pin it as a negative test (RI-012).' [out]
work/139/02-improvements.md:46 restored: '' [gone] -> '2. The L7 template heading `## RI-<NNN>:` is inside the comment on purpose. Use `^## RI-\\d{3}:` (01 finding 19).' [out]
work/139/02-improvements.md:47 restored: '' [gone] -> '3. Line numbers must come from the original text. `_md_lines` deletes comment newlines (01 finding 11).' [out]
work/139/02-improvements.md:48 restored-prefix-changed: '` closes it. Do not reuse `_md_lines`, which drops comments before it tracks fences (077 gap, check_pipeline L357-360).' [out] -> '4. Order of states: outside a comment, fences hide `OPENER`. Inside an open comment, fences mean nothing and the first line containing `CLOSER` closes it. Do not reuse `_md_lines`, which drops comments before it tracks fences (077 gap, check_pipeline L357-360).' [out]
work/139/02-improvements.md:49 restored-prefix-changed: '5. The closer search includes the opener line itself, so `` close at once. Do not search only after `start + 4` (MDN ja: text may not start with `>` / `->`; CommonMark end condition is "line contains `CLOSER`").' [out] -> '5. The closer search includes the opener line itself, so `OPENER>` and `OPENER->` close at once. Do not search only after `start + 4` (MDN ja: text may not start with `>` / `->`; CommonMark end condition is "line contains `CLOSER`").' [out]
work/139/03-handoff.md:6 restored-prefix-changed: '| 01 F1: CommonMark 0.31.2 §4.6 type 2 starts on a line that "begins with the string ``" | https://spec.commonmark.org/0.31.2/ (fetched 2026-11-30) | VERIFIED | - |' [out] -> '| 01 F1: CommonMark 0.31.2 §4.6 type 2 starts on a line that "begins with the string `OPENER`" and ends at a line that "contains the string `CLOSER`" | https://spec.commonmark.org/0.31.2/ (fetched 2026-11-30) | VERIFIED | - |' [out]
work/139/03-handoff.md:11 restored-prefix-changed: '| 01 F6: GFM inline HTML comment definition; comment-like text that does not match is shown literally (Examples 645, 646) | https://gfm.docschina.org/Inlines/Raw HTML.html (mirror; 645 `foo ` gives escaped text) | VERIFIED | - |' [out] -> '| 01 F6: GFM inline HTML comment definition; comment-like text that does not match is shown literally (Examples 645, 646) | https://gfm.docschina.org/Inlines/Raw HTML.html (mirror; 645 `foo OPENER not a comment -- two hyphens CLOSER` gives escaped text) | VERIFIED | - |' [out]
work/139/03-handoff.md:16 restored-prefix-changed: '| 01 F11: `_md_lines` drops comments with `re.sub(r"", "", text, flags=re.S)` at L750, which removes the newlines inside a multi-line comment, so its rows are not file line numbers | scripts/check_pipeline.py L750 | VERIFIED | - |' [out] -> '| 01 F11: `_md_lines` drops comments with `re.sub(r"OPENER.*?CLOSER", "", text, flags=re.S)` at L750, which removes the newlines inside a multi-line comment, so its rows are not file line numbers | scripts/check_pipeline.py L750 | VERIFIED | - |' [out]
work/139/03-handoff.md:21 restored-prefix-changed: '| 01 F16: .claude has 0 ``; ripgrep skips hidden dirs under a root search | Grep path .claude (R3): 1 match for `Fact Checker`, 0 for `<!`, `CLOSER` and fences | WRONG (second half) | First half VERIFIED. The Grep tool used here found `.claude/agents/r3-fact-checker.md` from a repo-root search, so "a root search skips .claude" does not hold for this tool. What stays: the test uses explicit paths under `.claude` |' [out] -> '| 01 F16: .claude has 0 `OPENER` and 0 `CLOSER`; ripgrep skips hidden dirs under a root search | Grep path .claude (R3): 1 match for `Fact Checker`, 0 for `<!`, `CLOSER` and fences | WRONG (second half) | First half VERIFIED. The Grep tool used here found `.claude/agents/r3-fact-checker.md` from a repo-root search, so "a root search skips .claude" does not hold for this tool. What stays: the test uses explicit paths under `.claude` |' [out]
work/139/03-handoff.md:22 restored-prefix-changed: '| 01 F17: templates have 10 `` over templates/ (one of each per line; same 10 lines apart from L3 and L6); Read daily-audit.md, verification.md, build-report.md | VERIFIED | - |' [out] -> '| 01 F17: templates have 10 `OPENER` openers, 9 closed on the same line, daily-audit L3 opens and L6 closes, all at column 0 | Grep -o `OPENER` and `CLOSER` over templates/ (one of each per line; same 10 lines apart from L3 and L6); Read daily-audit.md, verification.md, build-report.md | VERIFIED | - |' [out]
work/139/03-handoff.md:23 restored-prefix-changed: '| 01 F18: recurring-issues L6 is closed by L13; "two more" literal strings, L187 and L188, both in code spans | Grep `` over logs/recurring-issues.md: L6, L13, L187, L188, L191 | WRONG (count) | Three more lines, not two: L187 (`CLOSER`), L188 (``), L191 (`CLOSER` inside the backticked grep command). All in backticks, none at line start. Totals in scope: 12 literal `` |' [out] -> '| 01 F18: recurring-issues L6 is closed by L13; "two more" literal strings, L187 and L188, both in code spans | Grep `OPENER` or `CLOSER` over logs/recurring-issues.md: L6, L13, L187, L188, L191 | WRONG (count) | Three more lines, not two: L187 (`CLOSER`), L188 (`OPENER` and `CLOSER`), L191 (`CLOSER` inside the backticked grep command). All in backticks, none at line start. Totals in scope: 12 literal `OPENER`, 14 literal `CLOSER` |' [out]
work/139/03-handoff.md:27 restored: '| 01 Numbers: 1+8+7+2 = 18 files; 10+1+0 = 11 line-start openers, +1 code-span = 12 `' [out] -> '| 01 Numbers: 1+8+7+2 = 18 files; 10+1+0 = 11 line-start openers, +1 code-span = 12 `OPENER`; 18-1 = 17 headings; line = newlines before match + 1 (5+1 = 6) | Self-check rows 1-5 | VERIFIED | - |' [out]
work/139/03-handoff.md:28 restored-prefix-changed: '` on the same line, so the literal "every `` before the next `' [out] -> '| 02: RI-017\'s literal guardrail wording "fails at head in two places" (L188 code-span `OPENER` and L7 heading) | logs/recurring-issues.md L188, L7 | WRONG | One place. L188\'s `OPENER` is closed by `CLOSER` on the same line, so the literal "every `OPENER` ... matching `CLOSER` before the next `OPENER`" passes at head (01 F18 says the same). Only the heading clause fails (L7). An unclosed code-span `OPENER` is the latent false failure; a fixture pins it (step 6) |' [out]
work/139/03-handoff.md:29 restored-prefix-changed: '` after it on the same line | logs/audit/2026-11-19-077.md L81-82 | VERIFIED | - |' [out] -> '| 02: A1 scanned 148 work/*/05 and 06 files, 0 lines open `OPENER` with no `CLOSER` after it on the same line | logs/audit/2026-11-19-077.md L81-82 | VERIFIED | - |' [out]
work/139/03-handoff.md:33 restored-prefix-changed: '| 02 FOR 1: the closer test is "this line (opener line included) contains `CLOSER`", so `` close on their own line | https://spec.commonmark.org/0.31.2/ ("If the first line meets both the start condition and the end condition, the block will contain just that line") | VERIFIED | - |' [out] -> '| 02 FOR 1: the closer test is "this line (opener line included) contains `CLOSER`", so `OPENER>` and `OPENER->` close on their own line | https://spec.commonmark.org/0.31.2/ ("If the first line meets both the start condition and the end condition, the block will contain just that line") | VERIFIED | - |' [out]
work/139/03-handoff.md:36 restored: '| 02 FOR 2: 0 files at head have a nested opener | Grep -o `' [out] -> '| 02 FOR 2: 0 files at head have a nested opener | Grep -o `OPENER` per line (templates, recurring-issues); daily-audit L4-L5 have none | VERIFIED | - |' [out]
work/139/03-handoff.md:37 restored-prefix-changed: '` line from today\'s file "is the 8c9d8b3 shape" | request.md L9 names the 8c9d8b3 copy; its content was not read (no git) | UNSUPPORTED | Fixed: the main fixture is the real bytes of `git show 8c9d8b3:logs/recurring-issues.md`, stored in tests/ (I2 runs git, step 1). The synthetic deletion stays as a second case and is called synthetic |' [out] -> '| 02 FOR 3: a fixture made by deleting the first `CLOSER` line from today\'s file "is the 8c9d8b3 shape" | request.md L9 names the 8c9d8b3 copy; its content was not read (no git) | UNSUPPORTED | Fixed: the main fixture is the real bytes of `git show 8c9d8b3:logs/recurring-issues.md`, stored in tests/ (I2 runs git, step 1). The synthetic deletion stays as a second case and is called synthetic |' [out]
work/139/03-handoff.md:44 restored-prefix-changed: '| Lang zh-CN: "注释不能嵌套。换句话说，`` 会关闭注释。" = "Comments cannot be nested. In other words, the first `CLOSER` after `' [out] -> '| Lang zh-CN: "注释不能嵌套。换句话说，`OPENER` 之后的第一个 `CLOSER` 会关闭注释。" = "Comments cannot be nested. In other words, the first `CLOSER` after `OPENER` closes the comment." | https://developer.mozilla.org/zh-CN/docs/Web/HTML/Guides/Comments | VERIFIED | Translation checked against the original |' [out]
work/139/03-handoff.md:45 restored-prefix-changed: '` closes; "このテキストは文字列 `>` または `->` で始めることはできません。" | https://developer.mozilla.org/ja/docs/Web/HTML/Guides/Comments | VERIFIED | Translation checked |' [out] -> '| Lang ja: no nesting, first `CLOSER` closes; "このテキストは文字列 `>` または `->` で始めることはできません。" | https://developer.mozilla.org/ja/docs/Web/HTML/Guides/Comments | VERIFIED | Translation checked |' [out]
work/139/03-handoff.md:46 restored: '| Lang es: "Todo lo que va desde `' [out] -> '| Lang es: "Todo lo que va desde `OPENER` hasta el final del archivo desaparece..." ; "el comentario exterior termina antes de tiempo..." | https://coddy.tech/docs/es/html/comments | VERIFIED | Translation checked. Advice for HTML files, not markdown; one source with fr/pt |' [out]
work/139/03-handoff.md:47 restored: '' [gone] -> '| Lang fr: "Tout ce qui suit `OPENER` jusqu\'à la fin du fichier disparaît..." ; "le commentaire extérieur se termine trop tôt et la suite déborde sur la page." | https://coddy.tech/docs/fr/html/comments | VERIFIED | Translation checked |' [out]
work/139/03-handoff.md:48 restored: '' [gone] -> '| Lang pt: "Você pode dizer GitHub para ocultar o conteúdo do Markdown renderizado colocando o conteúdo em um comentário HTML." | https://docs.github.com/pt/enterprise-server@3.17/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax | VERIFIED | Translation checked |' [out]
work/139/03-handoff.md:49 restored: '' [gone] -> '| Lang pt: "Tudo depois de `OPENER` até o fim do arquivo some..." | https://coddy.tech/docs/pt/html/comments | VERIFIED | Translation checked |' [out]
work/139/03-handoff.md:50 restored-prefix-changed: '`" ; "Possiamo racchiudere in un commento anche molte righe"; nothing on unclosed or nested | https://www.html.it/pag/16031/commenti-in-html/ | VERIFIED | Translation checked |' [out] -> '| Lang it: "si racchiude il testo tra `OPENER` e `CLOSER`" ; "Possiamo racchiudere in un commento anche molte righe"; nothing on unclosed or nested | https://www.html.it/pag/16031/commenti-in-html/ | VERIFIED | Translation checked |' [out]
work/139/03-handoff.md:61 restored: '1. Opener: the renderer-faithful rule (a). A line with 0-3 spaces then `' [out] -> '1. Opener: the renderer-faithful rule (a). A line with 0-3 spaces then `OPENER`, outside a fence and outside a comment, opens a comment. A mid-line `OPENER` is a not-checked form, because GFM shows an unclosed one as text (F6).' [out]
work/139/03-handoff.md:62 restored: '' [gone] -> '2. Nesting: the strict rule stays, because the request asks for "closed before the next `OPENER`". Inside an open comment, any `OPENER` before the closer is NESTED, because comment text is raw.' [out]
work/139/03-handoff.md:63 restored: '' [gone] -> '3. Containers: `- OPENER` and `> OPENER` are not counted. A 1-3 space opener under a list item is counted to EOF (fails closed). Both are documented and pinned.' [out]
work/139/03-handoff.md:64 restored: '' [gone] -> '4. Heading pattern: `^## RI-\\d{3}:`.' [out]
work/139/03-handoff.md:65 restored: '' [gone] -> '5. Fixture: the real 8c9d8b3 copy, stored, plus the synthetic deletion.' [out]
work/139/03-handoff.md:66 restored: '' [gone] -> '6. Scope: work/ and logs/audit/ stay out. Step 9 makes them a follow-up item.' [out]
work/139/03-handoff.md:68 restored: '' [gone] -> '| Step | Change | Inputs | Outputs | How we check it | Feasibility |' [out]
work/139/03-handoff.md:69 restored: '' [gone] -> '|---|---|---|---|---|---|' [out]
work/139/03-handoff.md:70 restored-prefix-changed: "'` = 0; `grep -n -- '` (audit 2026-11-30 L114). I2 measures it |" [out] -> "| 1 | Fixture: I2 runs `git show 8c9d8b3:logs/recurring-issues.md > tests/md_comment_fixture_8c9d8b3_recurring_issues.md` (exact bytes; precedent tests/conjuncts_fixture_122_05.md). The test never runs git (RI-014, clone depth) | git object 8c9d8b3 | new fixture file | Gate, pasted in 05: `sha256sum` and `wc -l` of the fixture; `grep -c -- 'CLOSER'` = 0; `grep -n -- 'OPENER'` shows its first line-start `OPENER` at L6. If either check differs, stop and send 03 back to R3 | Not a filter. R3 could not run git; A1's record says 0 `CLOSER` (audit 2026-11-30 L114). I2 measures it |" [out]
work/139/03-handoff.md:71 restored-prefix-changed: '| 2 | Scanner in new `tests/test_md_comments.py`: `comment_scan(text) -> (problems, comment_lines, openers)`. Lines = `text.split("\\n")`, final empty element dropped. State machine: (i) Outside a comment, track fences with `check_pipeline.FENCE_OPEN` plus the `_md_lines` closer rule (an unclosed fence runs to EOF) and skip fenced lines. (ii) Outside a fence and a comment, `re.match(r" {0,3}` at index >= p+2 on that line, else the first later line that contains `CLOSER`; fences are ignored inside a comment. (iv) A `' [out] -> '| 2 | Scanner in new `tests/test_md_comments.py`: `comment_scan(text) -> (problems, comment_lines, openers)`. Lines = `text.split("\\n")`, final empty element dropped. State machine: (i) Outside a comment, track fences with `check_pipeline.FENCE_OPEN` plus the `_md_lines` closer rule (an unclosed fence runs to EOF) and skip fenced lines. (ii) Outside a fence and a comment, `re.match(r" {0,3}OPENER", line)` opens a comment at column p. (iii) The closer is the first `CLOSER` at index >= p+2 on that line, else the first later line that contains `CLOSER`; fences are ignored inside a comment. (iv) A `OPENER` after p+4 and before the closer gives NESTED at its line. (v) After a closer, the rest of that line is scanned for `OPENER`, which opens a comment the same way. (vi) No closer gives UNCLOSED, message `"<name>:<n> OPENER never closed; hides L<n>-L<end>"`. comment_lines = opener line through closer line, inclusive. Docstring: "CommonMark 0.31.2 §4.6 / GFM 0.29 type 2 block rule", the sources, and the not-checked forms. Stdlib `re` only; Python 3.10 syntax | text from `_read` | problem list `[(line, kind, end)]`, comment line set, opener count | Step 6 fixtures; mutants M1-M12 (step 7) | Rule applies to 18 of 18 files. 0 fenced lines skipped at head (Grep: 0 ``` or ~~~ in templates, .claude and recurring-issues) |' [out]
work/139/03-handoff.md:72 restored-prefix-changed: '` with -o (R3) |' [out] -> '| 3 | `test_repo_markdown_comments_closed`: scan logs/recurring-issues.md, `templates/*.md` and `(REPO/".claude").rglob("*.md")`, each read with `text, why = check_pipeline._read(p)` and `assert why is None` (path named). Pins: templates >= 8, .claude/agents >= 7, .claude/commands >= 2, recurring-issues present, total openers >= 11. Assert 0 problems, listing every message | 18 files at head | pass/fail with `file:line` messages | Passes at head with 0 problems and 11 openers. Each pin fails when its glob is emptied; M12 is killed | 11 of 11 line-start openers closed (9 same-line, 2 multi-line: daily-audit L3-L6, RI L6-L13); 0 nested; 0 reopened; 18 files; branch head 2026-11-30; Grep `OPENER` and `CLOSER` with -o (R3) |' [out]
work/139/03-handoff.md:75 restored-prefix-changed: '| 6 | Named fixture tests (each string is in Self-check): unclosed + span; 3-space opener counts; 4-space and tab are not openers; `` close on their line; the code-span lines `` x ``: 0 problems each); F-hidden-heading | literal strings | pytest results | Each expected value in Self-check holds | Fixtures only; each fixture has 1 known outcome (Self-check) |' [out] -> "| 6 | Named fixture tests (each string is in Self-check): unclosed + span; 3-space opener counts; 4-space and tab are not openers; `OPENER>` and `OPENER->` close on their line; the code-span lines `` x `OPENER` y `` and `` `OPENER` here `` are not openers (RI-012 negative); a `OPENER` inside a backtick fence, a tilde fence or an unclosed fence is skipped; a fence inside a comment is text; nested (line and inline); reopen after a closer; LF-only line numbers (form feed; multi-line comment before an unclosed opener); not-checked forms pinned as today's behaviour (mid-line `see OPENER x`, `- OPENER x`, `> OPENER x`, stray `CLOSER`: 0 problems each); F-hidden-heading | literal strings | pytest results | Each expected value in Self-check holds | Fixtures only; each fixture has 1 known outcome (Self-check) |" [out]
work/139/03-handoff.md:100 restored-prefix-changed: '| Literal strings (F18 fix) | ``: 10 + L13 + L187 + L188 + L191 | 12; 14 | holds |' [out] -> '| Literal strings (F18 fix) | `OPENER`: 10 + L6 + L188; `CLOSER`: 10 + L13 + L187 + L188 + L191 | 12; 14 | holds |' [out]
work/139/03-handoff.md:102 restored: '| Line number (steps 2, 5) | newlines before match + 1 | RI L6: 5 + 1 = 6. Fixture `"a\\nb\\n' [out] -> '| Line number (steps 2, 5) | newlines before match + 1 | RI L6: 5 + 1 = 6. Fixture `"a\\nb\\nOPENER x\\nc\\n"`: `OPENER` at offset 4 with 2 newlines before it, so L3; split gives 5 elements, the last (empty) is dropped, 4 lines: UNCLOSED (3, end 4), "hides L3-L4" | holds |' [out]
work/139/03-handoff.md:103 restored-prefix-changed: '", p+2)` | ``: index 2 reads `---`, index 3 reads `CLOSER`, closed. M3 `find("CLOSER", 4)`: `>` and `->` hold none, so UNCLOSED (fixture has no later `CLOSER`) | holds |' [out] -> '| Closer index >= p+2 (step 2) | `line.find("CLOSER", p+2)` | `OPENER>`: index 2 = 0+2, closed. `OPENER->`: index 2 reads `---`, index 3 reads `CLOSER`, closed. M3 `find("CLOSER", 4)`: `>` and `->` hold none, so UNCLOSED (fixture has no later `CLOSER`) | holds |' [out]
work/139/03-handoff.md:104 restored: '| Indent (step 2) | `re.match(" {0,3}' [out] -> '| Indent (step 2) | `re.match(" {0,3}OPENER")` | `"   OPENER x"` (3 spaces) matches: UNCLOSED L1. `"    OPENER x"` (4) and `"\\tOPENER x"` do not: 0 problems | holds |' [out]
work/139/03-handoff.md:105 restored-prefix-changed: '"`: second `\\nc\\n"`: NESTED L2 | holds |' [out] -> '| Nested (step 2) | a `OPENER` in (p+4, closer) | `"OPENER a OPENER b CLOSER"`: second `OPENER` at 7, closer at 14, 7 < 14: NESTED L1. `"OPENER a\\nOPENER b\\nCLOSER\\nc\\n"`: NESTED L2 | holds |' [out]
work/139/03-handoff.md:106 restored-prefix-changed: '| Reopen (step 2) | rest of the closer line | `"x", 13)` = -1 on both lines: UNCLOSED L1, hides L1-L2. `" "`: 0 problems | holds |' [out] -> '| Reopen (step 2) | rest of the closer line | `"OPENER a CLOSERxOPENER b\\nc\\n"`: closer at 7-9, `OPENER` at 11, `find("CLOSER", 13)` = -1 on both lines: UNCLOSED L1, hides L1-L2. `"OPENER a CLOSER OPENER b CLOSER"`: 0 problems | holds |' [out]
work/139/03-handoff.md:107 restored-prefix-changed: '| Fences (step 2) | skipped outside a comment, text inside | `"```\\n\\nok\\n"`: 0 (M8 gives UNCLOSED L1) | holds |' [out] -> '| Fences (step 2) | skipped outside a comment, text inside | `"```\\nOPENER x\\n```\\nok\\n"` and its `~~~` twin: 0 problems (M2 gives UNCLOSED L2). `"```\\nOPENER x\\n"`: 0. `"OPENER\\n```\\nCLOSER\\nok\\n"`: 0 (M8 gives UNCLOSED L1) | holds |' [out]
work/139/03-handoff.md:108 restored-prefix-changed: '| LF-only lines (step 2) | `split("\\n")` | `"a\\x0cb\\n\\nc\\n' [out] -> '| LF-only lines (step 2) | `split("\\n")` | `"a\\x0cb\\nOPENER\\n"`: L2 (splitlines would say L3, M10). `"OPENER a\\nb\\nCLOSER\\nc\\nOPENER d\\n"`: UNCLOSED L5 (an `_md_lines`-style removal would say L2) | holds |' [out]
work/139/03-handoff.md:109 restored: '' [gone] -> '| Code span (RI-012) | line-start only | `` "x `OPENER` y\\n" `` and `` "`OPENER` here\\n" ``: 0 problems (M5 gives UNCLOSED L1) | holds |' [out]
work/139/03-handoff.md:110 restored: '' [gone] -> '| Clause c1 "0-3 spaces then `OPENER`, outside fence and comment, opens" | fixtures: unclosed and 3-space (reported); 4-space, tab, code-span, fenced (not reported) | as above | holds |' [out]
work/139/03-handoff.md:111 restored-prefix-changed: '` at or after p+2, own line included" | ``, daily-audit L3-L6 shape, head | as above | holds |' [out] -> '| Clause c2 "closed by the first `CLOSER` at or after p+2, own line included" | `OPENER>`, `OPENER->`, daily-audit L3-L6 shape, head | as above | holds |' [out]
work/139/03-handoff.md:113 restored: '| Clause c4 "a `' [out] -> '| Clause c4 "a `OPENER` before the closer: NESTED at its line" | nested, line and inline | as above | holds |' [out]
work/139/03-handoff.md:114 restored: '' [gone] -> '| Clause c5 "the rest of a closer line is scanned again" | reopen, re-closed | as above | holds |' [out]
work/139/03-handoff.md:115 restored: '' [gone] -> '| Clause c6 "inside a comment, fence lines are text" | fence-in-comment | as above | holds |' [out]
work/139/03-handoff.md:116 restored: '' [gone] -> '| Clause c7 "outside a comment, fenced lines are skipped; an unclosed fence runs to EOF" | backtick, tilde, unclosed fence | as above (CommonMark §4.5: the code block runs to the end of the document) | holds |' [out]
work/139/03-handoff.md:117 restored: '' [gone] -> '| Clause c8 "line numbers count LF only" | form feed; multi-line comment before | as above | holds |' [out]
work/139/03-handoff.md:118 restored-prefix-changed: '`" | not-checked fixtures, 0 problems each | 0 such lines in the 18 files (Grep: all 11 openers at column 0, no container forms, no other line-start HTML) | holds (pinned as today\'s behaviour) |' [out] -> '| Clause c9 "not checked: mid-line `OPENER`, `- OPENER`, `> OPENER`, stray `CLOSER`" | not-checked fixtures, 0 problems each | 0 such lines in the 18 files (Grep: all 11 openers at column 0, no container forms, no other line-start HTML) | holds (pinned as today\'s behaviour) |' [out]
work/139/04-build-plan.md:9 restored: '- C2 (edge case; extra research 2): a UTF-8 BOM. `_read` decodes with "utf-8", not "utf-8-sig", so a leading U+FEFF stays in the text, and `re.match(" {0,3}' [out] -> '- C2 (edge case; extra research 2): a UTF-8 BOM. `_read` decodes with "utf-8", not "utf-8-sig", so a leading U+FEFF stays in the text, and `re.match(" {0,3}OPENER")` misses `\ufeffOPENER`. cmark-gfm skips the BOM on the first line, so the renderer would hide the file but the scanner would not report it. Fix: `_lines` drops one leading U+FEFF before splitting (line numbers unchanged). New fixture `bom_unclosed` and mutant M13. 0 BOMs in the 18 files today (Grep `\\x{FEFF}`).' [out]
work/139/04-build-plan.md:10 restored: '' [gone] -> "- C3 (order): problems are returned `sorted` by (line, kind). Inside an open comment, every `OPENER` gives NESTED (03 decision 2), and the scanner adds UNCLOSED only at EOF. Without sorting, a later NESTED row would come before the L6 UNCLOSED and break 03 step 5's `problems[0]` assert. Whether the 8c9d8b3 copy has a mid-line `OPENER` after L6 is not measured (the orchestrator's gate counted only line-start openers), so I2 adds `grep -c -- 'OPENER'` to the step 1 gate." [out]
work/139/04-build-plan.md:11 restored: '' [gone] -> "- C4 (absent-case tests made testable): 03's Missing inputs rows become helper functions that take a root or path (`scope_files`, `scan_paths`, `load_fixture`), so each absent case runs on tmp_path and never edits the repo." [out]
work/139/04-build-plan.md:12 restored-prefix-changed: "'` -> `0` and `grep -n '^ \\{0,3\\}" [out] -> "- C5 (fixture gate): the orchestrator already ran, on 8c9d8b3, `grep -c -- 'CLOSER'` -> `0` and `grep -n '^ \\{0,3\\}OPENER' | head -2` -> `6:OPENER Entry format:` (only line). I2 repeats these on the stored file and adds `sha256sum`, `wc -l`, `grep -c -- 'OPENER'` and `grep -c APP_SECRET` (must be 0), all pasted in 05. If either 03 value differs, stop (03 step 1)." [out]
work/139/04-build-plan.md:13 restored: '' [gone] -> '- C6 (reopen rule labelled): 03 (v) rescans the rest of a closer line. In CommonMark that rest stays inside the same raw HTML block. Whether GitHub\'s output then hides later text is not measured, so the docstring calls (v) "strict, fails closed", the same as NESTED (the request\'s rule). This is not a renderer claim.' [out]
work/139/04-build-plan.md:15 restored: '' [gone] -> '## Extra research (with sources)' [out]
work/139/04-build-plan.md:16 restored: '' [gone] -> '1. Claude Code creates worktrees "under `.claude/worktrees/<name>/` at your repository root" by default, and subagent worktrees live there too ([code.claude.com/docs/en/worktrees](https://code.claude.com/docs/en/worktrees.md)). An rglob over `.claude` would read those checkouts. That gives C1.' [out]
work/139/04-build-plan.md:17 restored: '' [gone] -> '2. cmark-gfm `blocks.c::S_process_line`: `// Skip UTF-8 BOM.` `if (parser->line_number == 0 && input.len >= 3 && memcmp(input.data, "\\xef\\xbb\\xbf", 3) == 0) parser->offset += 3;`. The type 2 end check is `scan_html_block_end_2(input, parser->first_nonspace)` in `add_text_to_container` ([cmark-gfm 0.2.6 blocks.c](https://hackage-content-origin.haskell.org/package/cmark-gfm-0.2.6/candidate/src/cbits/blocks.c)). So GitHub\'s renderer library strips a BOM before it looks for a line-start `OPENER`. That gives C2. BOM treatment is discussed upstream at [talk.commonmark.org 1832](https://talk.commonmark.org/t/treatment-of-unicode-bom-u-feff/1832).' [out]
work/139/04-build-plan.md:18 restored: '' [gone] -> '3. Raw-HTML forms not checked, added to the docstring list (03 c9). A line-start `OPENER` inside a type 1, 6 or 7 HTML block (e.g. after a `<div>` line with no blank line between) belongs to that block and is not a new type 2 start (CommonMark 0.31.2 §4.6, [spec](https://spec.commonmark.org/0.31.2/); the same source as 03 rows 1-3). The scanner reports it as an opener anyway, which fails closed. There are 0 such lines in the 18 files (03 F17/F18: all 11 openers at column 0, none after an HTML line). This is pinned by fixture `not_checked_after_div`.' [out]
work/139/04-build-plan.md:19 restored: '' [gone] -> "4. A simpler method was considered and rejected: a stdlib `html.parser`-based check. It treats the whole file as HTML, so a code-span `OPENER` (RI L188) becomes a comment. That is the RI-012 substring risk. A markdown parser dependency is ruled out by pyproject (03 F14). 03's line state machine stays." [out]
work/139/04-build-plan.md:21 restored: '' [gone] -> '## Files to create/change' [out]
work/139/04-build-plan.md:22 restored: '' [gone] -> '1. Create `tests/md_comment_fixture_8c9d8b3_recurring_issues.md`: I2 writes it with `git show 8c9d8b3:logs/recurring-issues.md > tests/md_comment_fixture_8c9d8b3_recurring_issues.md` (exact bytes; precedent tests/conjuncts_fixture_122_05.md). Gate per C5, pasted in 05.' [out]
work/139/04-build-plan.md:23 restored: '' [gone] -> '2. Create `tests/test_md_comments.py` (stdlib `re`, `importlib.util`, `pathlib`, pytest; Python 3.10 syntax; reads only through `cp._read`):' [out]
work/139/04-build-plan.md:24 restored-prefix-changed: '`, a `' [out] -> '   - Module docstring: "CommonMark 0.31.2 §4.6 / GFM 0.29 type 2 HTML block rule" with the spec URLs (03 rows 1-4, 33-34, 42). Strict choices: NESTED, reopen (C6). Not-checked forms: mid-line `OPENER`, `- OPENER`, `> OPENER`, stray `CLOSER`, a `OPENER` line inside a type 1/6/7 HTML block (fails closed), and container-indented openers (fail closed, 03 decision 3). BOM handling (C2). Scope and why not rglob (C1). Known gap: work/ and logs/audit/ are out of scope (03 step 9).' [out]
work/139/04-build-plan.md:25 restored: '' [gone] -> '   - `cp = ...spec_from_file_location("check_pipeline_139", REPO / "scripts" / "check_pipeline.py")`; `from conftest import REPO`.' [out]
work/139/04-build-plan.md:26 restored: '' [gone] -> '   - `OPENER = re.compile(r" {0,3}OPENER")` (`.match` only); `HEADING = re.compile(r"## RI-\\d{3}:")` (`.match` only); `TEMPLATE_HEADING = "## RI-<NNN>: <short name>"`.' [out]
work/139/04-build-plan.md:27 restored: '' [gone] -> '   - `_lines(text) -> list[str]`: drop one leading `"\ufeff"` (C2); `text.split("\\n")`; drop the final element when it is `""` (03 row 35: LF only, never `splitlines`).' [out]
work/139/04-build-plan.md:28 restored-prefix-changed: '", p + 2)` on the opener line and `line.find("CLOSER")` on later lines. NESTED is any `' [out] -> '   - `comment_scan(text) -> (problems, comment_lines, openers)`: 03 step 2 (i)-(vi) as written. The closer is `line.find("CLOSER", p + 2)` on the opener line and `line.find("CLOSER")` on later lines. NESTED is any `OPENER` at index >= p+4 on the opener line, or anywhere on later lines, before the closer index. Reopen scans from the closer index + 3. Outside a comment, a fence open is `cp.FENCE_OPEN.fullmatch(line)`, with no backtick in a backtick info string, and the fence closer is the `_md_lines` regex (L758), copied. `problems` = `sorted` list of `(line, kind, end)` with kind `"UNCLOSED"` (end = last line number) or `"NESTED"` (end = line) (C3). `comment_lines` = set of opener..closer lines inclusive (to the last line for UNCLOSED). `openers` = count of comments opened.' [out]
work/139/04-build-plan.md:29 restored: '' [gone] -> '   - `message(name, problem) -> str`: UNCLOSED `f"{name}:{n} OPENER never closed; hides L{n}-L{end}"`; NESTED `f"{name}:{n} OPENER inside an open comment (comments do not nest)"`.' [out]
work/139/04-build-plan.md:30 restored: '' [gone] -> '   - `hidden_headings(text, comment_lines) -> (visible, hidden)`: line numbers of `HEADING.match` lines, split by membership.' [out]
work/139/04-build-plan.md:31 restored: '' [gone] -> '   - `scope_files(root) -> (files, problems)`: `root/"logs"/"recurring-issues.md"` (missing -> `"missing: logs/recurring-issues.md"`), and `sorted(glob("*.md"))` of `templates`, `.claude/agents`, `.claude/commands`; an empty glob -> `f"no files under {dir}"`. Never rglob (C1).' [out]
work/139/04-build-plan.md:32 restored: '' [gone] -> '   - `scan_paths(paths, root) -> (messages, openers)`: `text, why = cp._read(p)`; if `why`: message `f"{why} ({cp._UNREAD.get(cp._shown(p), \'?\')})"` and continue (never "no comments"); else run comment_scan and add `message(p.relative_to(root).as_posix(), x)` for each problem.' [out]
work/139/04-build-plan.md:33 restored: '' [gone] -> '   - `load_fixture(path) -> (text, problem)`: `None, f"fixture missing: {path}"` when not a file; else `_read`, with an unreadable file reported the same way. Never `pytest.skip`.' [out]
work/139/04-build-plan.md:35 restored: '' [gone] -> "No other file changes. RI-017 in logs/recurring-issues.md (status, the C1 wording) is A1's (item 036). 05 names it, together with 03 step 9's follow-up (work/*/*.md, logs/audit/*.md, `_md_lines` order, check_pipeline L357-360)." [out]
work/139/04-build-plan.md:37 restored: '' [gone] -> '## Tests and checks' [out]
work/139/04-build-plan.md:38 restored: '' [gone] -> "`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113)." [out]
work/139/04-build-plan.md:39 restored: '' [gone] -> "A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121)." [out]
work/139/04-build-plan.md:40 restored: '' [gone] -> "For this item: I2 runs `python3 scripts/check_pipeline.py --added '^(def _read|def _shown|FENCE_OPEN|_UNREAD)' -- scripts/check_pipeline.py` before building. A `k > 0` on any open branch means that branch changes a name this test imports, and I2 notes it in 05." [out]
work/139/04-build-plan.md:42 restored: '' [gone] -> 'Tests in tests/test_md_comments.py (ids only):' [out]
work/139/04-build-plan.md:43 restored: '' [gone] -> '- `test_repo_markdown_comments_closed`: `scope_files(REPO)` then `scan_paths`. Asserts 0 messages (all listed) and openers >= 11 (03 step 3).' [out]
work/139/04-build-plan.md:44 restored: '' [gone] -> '- `test_scope_pins`: templates >= 8, .claude/agents >= 7, .claude/commands >= 2, recurring-issues present, 0 scope problems.' [out]
work/139/04-build-plan.md:45 restored: '' [gone] -> '- `test_claude_md_dirs_in_scope`: the set of `REPO/".claude"/*/*.md` files equals the agents ∪ commands files (C1).' [out]
work/139/04-build-plan.md:46 restored: '' [gone] -> '- `test_scope_ignores_worktrees`: in tmp_path, a valid scope tree plus `.claude/worktrees/x/.claude/agents/bad.md` holding `"OPENER x\\n"`. Asserts scope_files does not list bad.md and scan_paths gives 0 messages (C1).' [out]
work/139/04-build-plan.md:47 restored: '' [gone] -> '- `test_ri_headings_visible`: >= 17 visible, 0 hidden, and the `TEMPLATE_HEADING` line is in comment_lines (03 step 4).' [out]
work/139/04-build-plan.md:48 restored: '' [gone] -> '- `test_hidden_heading_fixture`: `"OPENER\\n## RI-001: x\\n"` gives hidden == [2].' [out]
work/139/04-build-plan.md:49 restored: '' [gone] -> '- `test_8c9d8b3_copy_fails_at_line_6`: `load_fixture` gives no problem. The first problem is `(6, "UNCLOSED", <line count>)`, and its message starts with `logs/recurring-issues.md@8c9d8b3:6 `. hidden_headings gives > 0 hidden (03 step 5; request "Done").' [out]
work/139/04-build-plan.md:50 restored-prefix-changed: '` removed gives a first problem `(6, "UNCLOSED", _)` (synthetic).' [out] -> '- `test_closer_dropped_from_head_copy_fails_at_line_6`: the head text with its first line equal to `CLOSER` removed gives a first problem `(6, "UNCLOSED", _)` (synthetic).' [out]
work/139/04-build-plan.md:52 restored: '  - `unclosed`: `"a\\nb\\n' [out] -> '  - `unclosed`: `"a\\nb\\nOPENER x\\nc\\n"` -> [(3, UNCLOSED, 4)]' [out]
work/139/04-build-plan.md:53 restored: '' [gone] -> '  - `three_space`, `four_space`, `tab`' [out]
work/139/04-build-plan.md:54 restored-prefix-changed: '`), `short_dash_gt` (`' [out] -> '  - `short_gt` (`OPENER>`), `short_dash_gt` (`OPENER->`)' [out]
work/139/04-build-plan.md:55 restored: '' [gone] -> '  - `code_span_mid`, `code_span_start`' [out]
work/139/04-build-plan.md:56 restored: '' [gone] -> '  - `backtick_fence`, `tilde_fence`, `unclosed_fence`, `fence_in_comment`' [out]
work/139/04-build-plan.md:57 restored: '' [gone] -> '  - `nested_line`, `nested_inline`' [out]
work/139/04-build-plan.md:58 restored: '' [gone] -> '  - `reopen_unclosed`, `reopen_closed`' [out]
work/139/04-build-plan.md:59 restored: '' [gone] -> '  - `lf_only_formfeed`, `lf_only_after_multiline`' [out]
work/139/04-build-plan.md:60 restored: '' [gone] -> '  - `daily_audit_shape` (opener L1, closer L4, 0 problems)' [out]
work/139/04-build-plan.md:61 restored: '' [gone] -> '  - `bom_unclosed`: `"\ufeffOPENER x\\nb\\n"` -> [(1, UNCLOSED, 2)]' [out]
work/139/04-build-plan.md:62 restored: '' [gone] -> '  - `not_checked_midline`, `not_checked_list`, `not_checked_quote`, `stray_closer` (0 problems each)' [out]
work/139/04-build-plan.md:63 restored: '' [gone] -> '  - `not_checked_after_div`: `"<div>\\nOPENER x\\n"` -> [(2, UNCLOSED, 2)], fails closed, pinned as today\'s behaviour.' [out]
work/139/04-build-plan.md:65 restored: '' [gone] -> '  Each expected value is the one in 03 Self-check rows 102-119.' [out]
work/139/04-build-plan.md:66 restored: '' [gone] -> '- `test_message_format`: the exact UNCLOSED and NESTED strings.' [out]
work/139/04-build-plan.md:67 restored: '' [gone] -> '- `test_missing_inputs[unreadable]`: a tmp `.md` of `b"OPENER \\xff\\n"` gives a message `"<path> unreadable (not UTF-8 at byte 5)"`, never 0 messages.' [out]
work/139/04-build-plan.md:68 restored: '' [gone] -> '- `test_missing_inputs[empty_dir]`: tmp scope with an empty `.claude/commands` gives `"no files under .claude/commands"`.' [out]
work/139/04-build-plan.md:69 restored: '' [gone] -> '- `test_missing_inputs[no_ri_file]`: tmp scope with no logs/recurring-issues.md gives `"missing: logs/recurring-issues.md"`.' [out]
work/139/04-build-plan.md:70 restored: '' [gone] -> '- `test_missing_inputs[fixture_missing]`: `load_fixture(tmp_path/"none.md")` gives `"fixture missing: ..."`.' [out]
work/139/04-build-plan.md:72 restored: '' [gone] -> 'Checks:' [out]
work/139/04-build-plan.md:73 restored: '' [gone] -> '- step 1 gate (C5).' [out]
work/139/04-build-plan.md:74 restored: '' [gone] -> '- Full suite: 0 failed.' [out]
work/139/04-build-plan.md:75 restored: '' [gone] -> '- `python3.11 -m py_compile tests/test_md_comments.py` (RI-008).' [out]
work/139/04-build-plan.md:76 restored: '' [gone] -> "- Mutants via `python3 scripts/mutants.py --ref <build sha> --rows <scratch rows.json> --paths tests/test_md_comments.py` with PYTHONDONTWRITEBYTECODE=1 (RI-015/016; `Mutant base:` and `Mutant rows:` fields in 05). rows.json goes in the orchestrator's scratch dir, never in the repo." [out]
work/139/04-build-plan.md:77 restored: '' [gone] -> '- Conjunct rows per "Compound checks" below.' [out]
work/139/04-build-plan.md:79 restored: '' [gone] -> '## Rule trace' [out]
work/139/04-build-plan.md:80 restored: '' [gone] -> '| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |' [out]
work/139/04-build-plan.md:81 restored: '' [gone] -> '|---|---|' [out]
work/139/04-build-plan.md:82 restored: '' [gone] -> '| Decision 1: renderer-faithful opener, 0-3 spaces, outside fence and comment | `OPENER`, `comment_scan` (ii); fixtures three_space, four_space, tab, code_span_*; M4, M5, M12 |' [out]
work/139/04-build-plan.md:83 restored: '' [gone] -> '| Decision 2: NESTED inside an open comment | `comment_scan` NESTED; nested_line, nested_inline; M6; problems sorted (C3) |' [out]
work/139/04-build-plan.md:84 restored: '' [gone] -> '| Decision 3: containers not counted; 1-3 space under a list counted (fails closed) | docstring not-checked list; not_checked_list, not_checked_quote |' [out]
work/139/04-build-plan.md:85 restored: '' [gone] -> '| Decision 4: heading pattern `^## RI-\\d{3}:` | `HEADING`; test_ri_headings_visible; M7 |' [out]
work/139/04-build-plan.md:86 restored: '' [gone] -> '| Decision 5: real 8c9d8b3 copy plus synthetic deletion | Files 1; test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_fails_at_line_6 |' [out]
work/139/04-build-plan.md:87 restored: '' [gone] -> '| Decision 6: work/ and logs/audit/ out of scope | docstring known gap; 05 follow-up note (step 9) |' [out]
work/139/04-build-plan.md:88 restored: '' [gone] -> '| Step 1 fixture by git show plus gate | Files 1; C5 gate (adds `OPENER` count, line count, APP_SECRET 0) |' [out]
work/139/04-build-plan.md:89 restored: '' [gone] -> '| Step 2 scanner (i)-(vi), LF-only lines, stdlib, 3.10 | `_lines`, `comment_scan`, `message`; changed by C2 (BOM) and C3 (sorted); C6 labels (v) as strict |' [out]
work/139/04-build-plan.md:90 restored: '' [gone] -> '| Step 3 repo test, pins, `_read` | test_repo_markdown_comments_closed, test_scope_pins; changed by C1 (no rglob): test_claude_md_dirs_in_scope, test_scope_ignores_worktrees |' [out]
work/139/04-build-plan.md:91 restored: '' [gone] -> '| Step 4 heading test | test_ri_headings_visible, test_hidden_heading_fixture |' [out]
work/139/04-build-plan.md:92 restored: '' [gone] -> '| Step 5 8c9d8b3 and synthetic tests | as named; first problem after `sorted` (C3) |' [out]
work/139/04-build-plan.md:93 restored: '' [gone] -> '| Step 6 named fixtures | test_scan_fixture ids above, plus bom_unclosed (C2) and not_checked_after_div (research 3) |' [out]
work/139/04-build-plan.md:94 restored: '' [gone] -> '| Step 7 mutants M1-M12 | Mutant ids below, plus M13-M16 |' [out]
work/139/04-build-plan.md:95 restored: '' [gone] -> '| Step 8 full suite and py_compile | Checks |' [out]
work/139/04-build-plan.md:96 restored: '' [gone] -> '| Step 9 scope gap named in 05 | Files note; 05 Deviations |' [out]
work/139/04-build-plan.md:97 restored: '' [gone] -> '| Prevention guardrail note (RI-017 GUARDED when merged and M1 killed on main) | Expected result; A1 owns the RI text (036) |' [out]
work/139/04-build-plan.md:98 restored: '' [gone] -> '| Missing inputs: scoped file unreadable | `scan_paths`; test_missing_inputs[unreadable]; M15 |' [out]
work/139/04-build-plan.md:99 restored: '' [gone] -> '| Missing inputs: scoped glob empty | `scope_files`; test_missing_inputs[empty_dir], [no_ri_file]; M16 |' [out]
work/139/04-build-plan.md:100 restored: '' [gone] -> '| Missing inputs: 8c9d8b3 fixture missing | `load_fixture`; test_missing_inputs[fixture_missing] |' [out]
work/139/04-build-plan.md:101 restored: '' [gone] -> '| Missing inputs: ticker screen inputs n/a | DROPPED: no ticker screen or trade in this item (03 row) |' [out]
work/139/04-build-plan.md:102 restored: '' [gone] -> '| Self-check clauses c1-c10 | c1: three_space/four_space/tab/code_span/fences. c2: short_*/daily_audit_shape. c3: unclosed/8c9d8b3/synthetic. c4: nested_*. c5: reopen_*. c6: fence_in_comment. c7: backtick/tilde/unclosed_fence. c8: lf_only_*. c9: not_checked_* (plus after_div). c10: heading tests |' [out]
work/139/04-build-plan.md:103 restored: '' [gone] -> '| Feasibility (scope as a filter): 18 of 18 files, 11 openers, 17 headings, dated 2026-11-30 in 03 | pinned by test_scope_pins (8/7/2/1), the openers >= 11 assert, and the headings >= 17 assert |' [out]
work/139/04-build-plan.md:104 restored: '' [gone] -> '| 001 rule text the person follows | none changed (no slack, tolerance or cap) |' [out]
work/139/04-build-plan.md:106 restored: '' [gone] -> '## Guardrail tests' [out]
work/139/04-build-plan.md:107 restored: '' [gone] -> '- Feasibility: scope (03 step 3, "18 files, branch head 2026-11-30") → test_scope_pins (per-dir counts), test_claude_md_dirs_in_scope. Opener count 11 → `openers >= 11` in test_repo_markdown_comments_closed (M12). Headings 17 (2026-11-30) → test_ri_headings_visible `>= 17`.' [out]
work/139/04-build-plan.md:108 restored: '' [gone] -> '- Missing inputs: scoped file text → test_missing_inputs[unreadable]. Scoped glob → test_missing_inputs[empty_dir], [no_ri_file]. 8c9d8b3 fixture → test_missing_inputs[fixture_missing].' [out]
work/139/04-build-plan.md:109 restored: '' [gone] -> '- Compound checks: tests/test_md_comments.py::comment_scan, ::_lines, ::hidden_headings, ::scope_files, ::scan_paths, ::load_fixture → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py tests/test_md_comments.py <function> and of the same command with --check 05; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125). Regex sources `OPENER`, `HEADING` (d1) get their atom rows the same way.' [out]
work/139/04-build-plan.md:110 restored-prefix-changed: '` count 0; only line-start opener L6) → supports 03 step 1 and request "Done". I2\'s repeat on the stored file must match word for word, else Deviation and back to R3.' [out] -> '- Info rows: the orchestrator\'s 8c9d8b3 gate (`CLOSER` count 0; only line-start opener L6) → supports 03 step 1 and request "Done". I2\'s repeat on the stored file must match word for word, else Deviation and back to R3.' [out]
work/139/04-build-plan.md:129 restored: '  - M17 (problems not sorted): 8c9d8b3 only if the C5 `' [out] -> '  - M17 (problems not sorted): 8c9d8b3 only if the C5 `OPENER` count shows a mid-line `OPENER` after L6. Add a hand fixture `"OPENER a\\nOPENER b\\n"` asserting problems[0] == (1, UNCLOSED, 2) so M17 is killed either way.' [out]
work/139/04-build-plan.md:131 restored: '' [gone] -> '## Expected result' [out]
work/139/04-build-plan.md:132 restored: '' [gone] -> '- Branch head: tests/test_md_comments.py passes with 0 problems over 18 files and 11 openers. Full suite 0 failed. py_compile on 3.11 OK.' [out]
work/139/04-build-plan.md:133 restored: '' [gone] -> '- The 8c9d8b3 copy fails at `logs/recurring-issues.md@8c9d8b3:6 OPENER never closed; hides L6-L<wc -l>`, and its RI headings are hidden, which meets request "Done".' [out]
work/139/04-build-plan.md:134 restored: '' [gone] -> '- Every mutant id above is KILLED by its named test through scripts/mutants.py, with BASE exit 0 and the same ids in every row. Conjunct rows are covered (CHECK m + u = 0).' [out]
work/139/04-build-plan.md:135 restored: '' [gone] -> '- RI-017 moves to GUARDED when 139 is merged and M1 is killed on main (A1).' [out]
work/139/04-build-plan.md:136 restored: '' [gone] -> '- Recurring issues checked (open or ESCALATED):' [out]
work/139/04-build-plan.md:137 restored: '' [gone] -> '  - RI-001 (ESCALATED): every scope count is computed and dated in 03 and pinned by a test; no "always".' [out]
work/139/04-build-plan.md:138 restored: '' [gone] -> '  - RI-014 (OPEN): no git in the test; the fixture is stored bytes.' [out]
work/139/04-build-plan.md:139 restored: '' [gone] -> '  - RI-016 (OPEN): mutants run only through scripts/mutants.py with BASE and the template fields.' [out]
work/139/04-build-plan.md:140 restored: '' [gone] -> '  - RI-017 (OPEN): this item; this file has no line-start `OPENER`.' [out]
work/139/04-build-plan.md:141 restored: '' [gone] -> '- Also applied: RI-002 (absent inputs fail, never pass: C4 tests), RI-008, RI-012 (code-span negatives, M5), RI-015 (env per mutants.py), RI-006 (no typed mutant total).' [out]
work/139/04-build-plan.md:143 restored: '' [gone] -> 'Log fields: FIT WITH CHANGES | 2 files planned' [out]
work/139/04-build-plan.md:145 restored: '' [gone] -> '## Round 2 (2026-12-01, I1, after I2 stopped before building round 1)' [out]
work/139/04-build-plan.md:146 restored: '' [gone] -> 'Fit verdict: FIT WITH CHANGES (unchanged). Files planned: the same 2 (fixture and tests/test_md_comments.py); nothing is built yet.' [out]
work/139/04-build-plan.md:148 restored: '' [gone] -> '### What I2 found (relayed by the orchestrator; I2 wrote no file)' [out]
work/139/04-build-plan.md:149 restored-prefix-changed: '` on L13, L187, L188 and L191 (my Grep, 2026-12-01: `CLOSER` at 13, 187, 188, 191; line-start ``; backticks do not count inside a raw HTML block), removing L13 makes old L187 the closer. I2 measured on the draft at beaac7a: `problems [] openers 1 comment lines 6 - 186 count 181`, `visible [] hidden [14, 31, 56, 67, 77, 85, 93, 110, 117, 127, 141, 148, 153, 161, 169, 176, 184]`. My Grep line numbers, shifted down by 1 after the deletion, give the same: closer at new L186, the 17 headings at new L14-L184, all hidden.' [out] -> 'Round 1 (and 03 step 5 and step 7) expected `test_closer_dropped_from_head_copy_fails_at_line_6` to report `(6, "UNCLOSED", _)`. That outcome was asserted, never computed. At head, logs/recurring-issues.md has `CLOSER` on L13, L187, L188 and L191 (my Grep, 2026-12-01: `CLOSER` at 13, 187, 188, 191; line-start `OPENER` only at L6; 17 `## RI-\\d{3}:` headings at L15-L185). L187, L188 and L191 sit inside backticks in the RI-017 entry. Under the type 2 rule that 03 and this plan use (the comment ends at the first later line that contains `CLOSER`; backticks do not count inside a raw HTML block), removing L13 makes old L187 the closer. I2 measured on the draft at beaac7a: `problems [] openers 1 comment lines 6 - 186 count 181`, `visible [] hidden [14, 31, 56, 67, 77, 85, 93, 110, 117, 127, 141, 148, 153, 161, 169, 176, 184]`. My Grep line numbers, shifted down by 1 after the deletion, give the same: closer at new L186, the 17 headings at new L14-L184, all hidden.' [out]
work/139/04-build-plan.md:165 restored-prefix-changed: '- C8 (new hand fixture; extra research below): `test_scan_fixture[closer_in_code_span]`: `"` y\\n## RI-001: z\\n"` -> `[]` (the comment closes at L2 even though `CLOSER` is inside backticks). A second assert in `test_hidden_heading_fixture`, or a new `test_heading_after_code_span_closer`: for that text, hidden_headings gives visible == [3], hidden == []. This pins, on a 3-line string, the same rule the synthetic test depends on.' [out] -> '- C8 (new hand fixture; extra research below): `test_scan_fixture[closer_in_code_span]`: `"OPENER a\\nx `CLOSER` y\\n## RI-001: z\\n"` -> `[]` (the comment closes at L2 even though `CLOSER` is inside backticks). A second assert in `test_hidden_heading_fixture`, or a new `test_heading_after_code_span_closer`: for that text, hidden_headings gives visible == [3], hidden == []. This pins, on a 3-line string, the same rule the synthetic test depends on.' [out]
work/139/04-build-plan.md:203 restored-prefix-changed: '- RI-017 (OPEN, checked): this item. C11 names the limit of the scan for A1. This file has no line-start `` in it is mid-line.' [out] -> '- RI-017 (OPEN, checked): this item. C11 names the limit of the scan for A1. This file has no line-start `OPENER`, and every `CLOSER` in it is mid-line.' [out]
work/139/request.md:9 restored-prefix-changed: 'logs/recurring-issues.md L6 `` (`grep -c -- \'CLOSER\' logs/recurring-issues.md` = 0 at main 8c9d8b3). `git log -G\'^CLOSER\'`: the closer was removed in 5b11308 (2026-10-30, "Fix audit bugs 003-008"), which replaced the format block. Since then every `## RI-` entry renders inside a comment on GitHub (empty page for the person). Found by R3 on item 132 (side note in its hand-back, 2026-11-30), confirmed by A1. A1\'s daily commit 2026-11-30 closes it (fix branches may not edit this file, item 036).' [out] -> 'logs/recurring-issues.md L6 `OPENER Entry format:` had no closing `CLOSER` (`grep -c -- \'CLOSER\' logs/recurring-issues.md` = 0 at main 8c9d8b3). `git log -G\'^CLOSER\'`: the closer was removed in 5b11308 (2026-10-30, "Fix audit bugs 003-008"), which replaced the format block. Since then every `## RI-` entry renders inside a comment on GitHub (empty page for the person). Found by R3 on item 132 (side note in its hand-back, 2026-11-30), confirmed by A1. A1\'s daily commit 2026-11-30 closes it (fix branches may not edit this file, item 036).' [out]
work/139/request.md:12 restored-prefix-changed: 'Guardrail: tests/ test over logs/recurring-issues.md, templates/*.md, .claude/agents/*.md, .claude/commands/*.md: each `` before the next `OPENER` or end of file, and every `## RI-` heading in recurring-issues.md is outside a comment. Fixture: a file with an unclosed `OPENER` fails; mutant dropping the closer check is killed.' [out] -> 'Guardrail: tests/ test over logs/recurring-issues.md, templates/*.md, .claude/agents/*.md, .claude/commands/*.md: each `OPENER` is closed by `CLOSER` before the next `OPENER` or end of file, and every `## RI-` heading in recurring-issues.md is outside a comment. Fixture: a file with an unclosed `OPENER` fails; mutant dropping the closer check is killed.' [out]
logs/audit/2026-11-18-070.md:74 restored-prefix-changed: '  | drop the `` strip | killed |' [out] -> '  | drop the `OPENER CLOSER` strip | killed |' [out]
logs/audit/2026-11-19-077.md:81 restored: '   - (c) Fences in containers, and an unclosed `' [out] -> '   - (c) Fences in containers, and an unclosed `OPENER` in a fence. A1 scanned the 148 work/*/05 and 06 files today:' [out]
logs/audit/2026-11-19-077.md:82 restored-prefix-changed: '` after it on the same line.' [out] -> '     - 0 lines open a `OPENER` with no `CLOSER` after it on the same line.' [out]
logs/audit/2026-11-30.md:113 restored-prefix-changed: '| 139 | logs/recurring-issues.md L6 ``; no check reads markdown structure | Test: every `' [out] -> '| 139 | logs/recurring-issues.md L6 `OPENER Entry format:` unclosed since 5b11308 (2026-10-30): every RI entry renders inside an HTML comment, so the person sees an empty file on GitHub | Edit replaced the commented format block and dropped `CLOSER`; no check reads markdown structure | Test: every `OPENER` in recurring-issues.md, templates/, .claude/ closed before the next; `## RI-` headings outside comments | RI-017, 1 (new) |' [out]
logs/audit/2026-11-30.md:114 restored-prefix-changed: "' logs/recurring-issues.md` = 0 at 8c9d8b3. This commit closes the comment (format block restored) and adds RI-017. 139 runs with 131-138 on `daily-fixes/2026-11-30`." [out] -> "- Found by R3 on 132 (side note), confirmed: `grep -c -- 'CLOSER' logs/recurring-issues.md` = 0 at 8c9d8b3. This commit closes the comment (format block restored) and adds RI-017. 139 runs with 131-138 on `daily-fixes/2026-11-30`." [out]
TOTAL: 364 changed lines in 34 of 1270 files: restored 204, hidden 0, state 0, kept-empty 68, restored-prefix-changed 92
~~~
Totals: 296 lines with text restored (204 + 92), 0 newly hidden, 0 state changes, 68 rows kept empty, in 34 of 1270 files (55 files when kept-empty rows are counted).

Stop-rule check on (a) (03 step 6 list), script `/tmp/scratch/i2-142-r1-uhaqsjz1/readers.py`: for every listed row, is it in a 06/05/request/03/04 file and does its base or new text start with a label that file's reader reads, or (05/06) hold a pytest summary pattern, or is it a `|` row of an md named in a `conjuncts.py --check` command in work/*/05 or 06 (24 such md files, from `grep -ohE "conjuncts\.py[^\`]*--check[^\`|]*" work/*/05-build-report.md work/*/06-verification.md | grep -oE "(work|logs)/[^ \`]+\.md" | sort -u`; none of the 34 changed files is one of them):
```
HIT work/070/05-build-report.md:179 restored-prefix-changed ['pytest-summary-pattern']
HIT work/139/04-build-plan.md:146 restored ['Fit verdict:']
READERS {'no reader label': 294, 'reader hit': 2}
```
Reasoning for each hit (the other 294 rows sit in files or under labels no reader reads: 01/02 files, logs/audit, logs/recurring-issues.md, templates, `#` and `|` rows of 03/04 files, prose of 05/06/request files):
- work/070/05-build-report.md:179: the pytest-like text `(27 passed)` is visible in base and new alike (the row's start, up to `inside`, is unchanged); only a backticked `OPENER ... CLOSER` span at the end came back. The summary reader sees the same `27 passed`, and (b) is empty.
- work/139/04-build-plan.md:146 `Fit verdict: FIT WITH CHANGES (unchanged)...`: the first-line-only exception. `Fit verdict:` is read only as the first such line (`_first_verdict`), and L2 `Fit verdict: FIT WITH CHANGES` is visible in base and new. R3 predicted exactly this row (03 Fact check, AGAINST 1).
- 0 newly hidden rows anywhere (C1 only turns comments into text).

(b) Same tree, whole output, base copy against the build:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m python3 /tmp/scratch/i2-142-r1-uhaqsjz1/old_cp.py > /tmp/scratch/i2-142-r1-uhaqsjz1/b_old.txt 2>&1; echo "old exit $?"
old exit 1
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m python3 scripts/check_pipeline.py > /tmp/scratch/i2-142-r1-uhaqsjz1/b_new.txt 2>&1; echo "new exit $?"
new exit 1
$ diff -u /tmp/scratch/i2-142-r1-uhaqsjz1/b_old.txt /tmp/scratch/i2-142-r1-uhaqsjz1/b_new.txt; echo "diff (b) exit $?"
diff (b) exit 0
```
Empty, as R3 predicted (both 172 lines).

(c) before.txt (C5, 90746a8, orchestrator's dir, read only) against (b)'s new output:
```
$ diff -u /tmp/scratch/orch-142-facts-tuz95hgm/before.txt /tmp/scratch/i2-142-r1-uhaqsjz1/b_new.txt
--- /tmp/scratch/orch-142-facts-tuz95hgm/before.txt	2026-12-09 08:34:53.354934299 +0000
+++ /tmp/scratch/i2-142-r1-uhaqsjz1/b_new.txt	2026-12-09 09:26:21.013296680 +0000
@@ -139,7 +139,7 @@
 139: complete (FULL)
 140: complete (FULL)
 141: complete (FULL)
-142: in progress (FULL: next 02)
+142: in progress (FULL: next 05)
 143: STUCK (FULL, opened 2026-11-30, 9 day(s) with request.md only)
 144: STUCK (FULL, opened 2026-11-30, 9 day(s) with request.md only)
 145: STUCK (FULL, opened 2026-11-30, 9 day(s) with request.md only)
$ git log --format='%h %s' 90746a8..HEAD
d89968e Item 142: 09:08 | I1 | 142 | FIT WITH CHANGES | 3 files planned
178e185 Item 142: 08:53 | R3 | 142 | 48 verified, 8 fixed, 1 removed | READY
88a54e7 Item 142: 08:40 | R2 | 142 | 3 for / 3 against | languages: English, Mandarin Chinese, Spanish, Japanese, Dutch, Turkish, Arabic
```
The one changed line is 142's own (`next 02` -> `next 05`), explained by 88a54e7 (02), 178e185 (03) and d89968e (04). No other item's status line changed. Gate result: no stop condition holds, so the build is committed.

`--added` (04 Tests and checks), after `git fetch origin` (exit 0):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-32u0qwmz python3 scripts/check_pipeline.py --added '_md_lines|comment_scan|scope_files' -- scripts/check_pipeline.py scripts/conjuncts.py tests/test_md_comments.py
origin/claude/project-thread-f64g3k: k = 0 (bases a607ed4)
origin/claude/wheel-realtest-147: k = 0 (bases f98d552)
```
k = 0 on both: no caller or edit outside this plan.

Decision 3 (precedence), optional: pandoc 3.1.3 (`pandoc -f gfm -t html`; cmark-gfm is not installed). Its commonmark-hs reader is not GitHub, so this is information only. Output (delimiters shown as OPENER/CLOSER; an OPENER/CLOSER in the HTML is a real comment, `&lt;!--` is text):
```
F1 '<p>Prose <code>&lt;!--</code> here. Verdict: PASS (round 1) More\n<code>--&gt;</code> prose.</p>\n'
F2 '<p><code>x</code> OPENER y\nVerdict: PASS (round 1)\nz CLOSER</p>\n'
F5 '<p>see &lt;!-- x</p>\n<p>Verdict: PASS (round 1) y --&gt;</p>\n'
F13 '<p>a &lt;!-- b</p>\n<h2 id="h">H</h2>\n<p>c --&gt;</p>\n'
F16 '<p>x <code>a b &lt;!-- c</code> d --&gt;</p>\n'
F26 '<h2 id="a----b">a &lt;!-- b</h2>\n<p>c --&gt;</p>\n'
F20 '<p>a &lt;!-- b c OPENER d # e CLOSER</p>\n'
```
(pandoc's F1 input is the fixture's lines 2, 3 and 6 only, with `Verdict: PASS (round 1)` as line 2.) Agrees with the fixtures on F1, F2, F5, F13 and F26 (C1: the heading's OPENER is text, line 2 is shown). Differs on F16 (pandoc reads the span across the line break: named gap G1) and on F20 (pandoc applies the GFM 0.29 `--` rule, so the first OPENER is text and the comment starts at the second: named gap G4). Both are stated in the docstring; neither is a reader label case today ((b) is empty).

Missing inputs: base `git show` worked (exit 0); before.txt present; full clone; pandoc present (cmark-gfm absent, stated); interpreter for T9 below.

Full suite (T9), from the repo root on the build tree (byte-equal to the build commit below: the commit adds only this 05 on top of the three tested files; `git diff --stat` before the run listed exactly scripts/check_pipeline.py, tests/test_md_comments.py, tests/test_pipeline_check.py, `3 files changed, 352 insertions(+), 32 deletions(-)`), 09:26:05 to 09:30:20 UTC, run alone. Command `python3 -m pytest -q`; tail of the output:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1884 passed, 1 skipped in 254.81s (0:04:14)
```
Suite: 1 failed, 1884 passed, 1 skipped in 254.81s (0:04:14)

Base run for comparison (04 T9 "no new failure against the base run"): a scratch worktree of d89968e (`/tmp/scratch/i2-142-r1-uhaqsjz1/base-wt`, removed after), 09:19:17 to 09:24:57 UTC, `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-3wwwsl7m python3 -m pytest -q -p no:cacheprovider`:
```
=========================== short test summary info ============================
FAILED tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items
1 failed, 1835 passed, 1 skipped in 338.74s (0:05:38)
```
Same single failure; 1884 - 1835 = 49 new passing ids (41 `-k md_lines` ids in test_pipeline_check.py, 8 new ids in test_md_comments.py). The failure is the known one: its check_pipeline lines (grep of the `E` lines for STUCK, I3 FAIL, A1 FAIL, LOOP LIMIT, INCOMPLETE, UNTRACKED CHANGE, UNCOMMITTED STEP, SKIPPED) are byte-equal in the base and build runs (md5 `142a672af84565a6bc9eec32c0d744c0` both): `STUCK: 143, 144, 145`, `I3 FAIL: 122`, `A1 FAIL: none`, `LOOP LIMIT: 122 (round 4: I2, I3; ...)`, `INCOMPLETE: none`, `UNTRACKED CHANGE: none`. These name items 122 and 143-145 only (item 071: expected, not a defect of this build). The plain full-suite run had no bytecode guard, so the later commands use the new pyc dir `/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_`:
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 -c 'import sys; print(sys.dont_write_bytecode, sys.pycache_prefix)'
True /tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_
```

RI-008 (T9): `which python3.10` printed nothing; the compile test ran on /usr/bin/python3.11 (current python3 is 3.13.18):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 -m pytest -q -p no:cacheprovider -rA tests/test_safety.py -k compiles_on_oldest 2>&1 | grep -E "PASSED|SKIPPED|FAILED|passed|failed"
PASSED tests/test_safety.py::test_every_py_compiles_on_oldest_python
1 passed, 8 deselected in 0.28s
```

Changed-file count (items 012, 118, 123, 128), run before the build commit:
```
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs'; echo "git exit $?"
 M scripts/check_pipeline.py
 M tests/test_md_comments.py
 M tests/test_pipeline_check.py
git exit 0
$ env -u GIT_LITERAL_PATHSPECS git status --porcelain --no-renames -uall -- ':/' ':!/work' ':!/logs' | grep -c .
3
```
All 3 paths are this round's. Log field: `3 files changed`.

Build part written before the build commit (e2a7919); probe P (T8), the compound checks and the mutants follow it (items 053/124).

Probe P (T8, 03 step 8), a scratch worktree of the build commit (`git worktree add --detach /tmp/scratch/i2-142-r1-uhaqsjz1/probe-wt e2a7919`; the fixture copied over logs/recurring-issues.md there, restored with `git checkout HEAD -- logs/recurring-issues.md` (status then empty) and the worktree removed):
```
e2a7919 Item 142: I2 build (_md_lines reads HTML comments as GitHub does, wide md scope) + 05 build part
 M logs/recurring-issues.md
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 -m pytest -q -p no:cacheprovider tests/test_md_comments.py 2>&1 | grep -E "^(FAILED|E  +AssertionError)|passed|failed"
E       AssertionError: logs/recurring-issues.md:6 OPENER never closed; hides L6-L175
E       AssertionError: logs/recurring-issues.md: no line equal to the closer
FAILED tests/test_md_comments.py::test_repo_markdown_comments_closed - Assert...
FAILED tests/test_md_comments.py::test_ri_headings_visible - assert ([7, 24, ...
FAILED tests/test_md_comments.py::test_closer_dropped_from_head_copy_hides_headings
3 failed, 54 passed in 1.39s
```
(delimiters shown as OPENER/CLOSER.) `test_closer_dropped_from_head_copy_hides_headings` now fails with `logs/recurring-issues.md: no line equal to the closer`, not ValueError, as 03 step 8 asks.

Compound checks (04 Guardrail tests), lister output at the build commit (`git diff --quiet e2a7919 -- scripts/check_pipeline.py tests/test_md_comments.py` exit 0). The printed keys equal 04's predicted keys one for one (CONJUNCTS 12, 12, 39, 18, 2, as predicted); `_md_lines` locs are +42 ... +77 because its docstring holds the rule list (04 gave no locs). No unpredicted key, no missing one.

```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _fence_open; echo "exit $?"
_fence_open/call@+3.1:to-match FENCE_OPEN.fullmatch(line)
_fence_open/call@+3.1:to-search FENCE_OPEN.fullmatch(line)
_fence_open/and@+4.1:swap m and not (m[1][0] == "`" and "`" in m[2])
_fence_open/opnd@+4.1:drop m
_fence_open/opnd@+4.2:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/not@+4.1:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/and@+4.2:swap m[1][0] == "`" and "`" in m[2]
_fence_open/opnd@+4.3:drop m[1][0] == "`"
_fence_open/cmp@+4.1:ne m[1][0] == "`"
_fence_open/opnd@+4.4:drop "`" in m[2]
_fence_open/cmp@+4.2:not-in "`" in m[2]
_fence_open/np@FENCE_OPEN.1:hand  {0,3}(`{3,}|~{3,})(.*) ({ at 1)
NOT LISTED other-call 1
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 6
CONJUNCTS 12
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _para_end; echo "exit $?"
_para_end/or@+3.1:swap not line.strip(" \t") or _fence_open(line) or BLOCK_OPEN.match(line) or ATX.match(line)
_para_end/opnd@+3.1:drop not line.strip(" \t")
_para_end/not@+3.1:drop not line.strip(" \t")
_para_end/opnd@+3.2:drop _fence_open(line)
_para_end/opnd@+3.3:drop BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-fullmatch BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-search BLOCK_OPEN.match(line)
_para_end/opnd@+3.4:drop ATX.match(line)
_para_end/call@+3.2:to-fullmatch ATX.match(line)
_para_end/call@+3.2:to-search ATX.match(line)
_para_end/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
_para_end/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _md_inline; echo "exit $?"
_md_inline/call@+11.1:to-fullmatch TICKS.search(s, i)
_md_inline/call@+11.1:to-match TICKS.search(s, i)
_md_inline/and@+12.1:swap t is not None and (k == -1 or t.start() < k)
_md_inline/opnd@+12.1:drop t is not None
_md_inline/cmp@+12.1:is t is not None
_md_inline/opnd@+12.2:drop k == -1 or t.start() < k
_md_inline/or@+12.1:swap k == -1 or t.start() < k
_md_inline/opnd@+12.3:drop k == -1
_md_inline/cmp@+12.2:ne k == -1
_md_inline/cmp@+12.2:le k == -1
_md_inline/cmp@+12.2:ge k == -1
_md_inline/opnd@+12.4:drop t.start() < k
_md_inline/cmp@+12.3:le t.start() < k
_md_inline/cmp@+12.3:ge t.start() < k
_md_inline/cmp@+13.1:ne len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:le len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:ge len(u[0]) == len(t[0])
_md_inline/cmp@+14.1:is-not close is None
_md_inline/cmp@+16.1:ne k == -1
_md_inline/cmp@+16.1:le k == -1
_md_inline/cmp@+16.1:ge k == -1
_md_inline/cmp@+18.1:eq (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:lt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:gt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/call@+21.1:to-fullmatch ATX.match(s)
_md_inline/call@+21.1:to-search ATX.match(s)
_md_inline/or@+22.1:swap _para_end(lines[x]) or MD_CLOSE in lines[x]
_md_inline/opnd@+22.1:drop _para_end(lines[x])
_md_inline/opnd@+22.2:drop MD_CLOSE in lines[x]
_md_inline/cmp@+22.1:not-in MD_CLOSE in lines[x]
_md_inline/and@+23.1:swap x is not None and not _para_end(lines[x])
_md_inline/opnd@+23.1:drop x is not None
_md_inline/cmp@+23.1:is x is not None
_md_inline/opnd@+23.2:drop not _para_end(lines[x])
_md_inline/not@+23.1:drop not _para_end(lines[x])
_md_inline/re@TICKS.1:drop `+
_md_inline/re@TICKS.1:star `+
_md_inline/re@TICKS.1:opt `+
_md_inline/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 19
NOT LISTED subscript 12
NOT LISTED binop 12
NOT LISTED augassign 0
NOT LISTED int-constant 12
CONJUNCTS 39
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _md_lines; echo "exit $?"
_md_lines/cmp@+42.1:le j < len(lines)
_md_lines/cmp@+42.1:ge j < len(lines)
_md_lines/cmp@+44.1:is char is not None
_md_lines/call@+45.1:to-match re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+45.1:to-search re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+52.1:to-fullmatch BLOCK_OPEN.match(line)
_md_lines/call@+52.1:to-search BLOCK_OPEN.match(line)
_md_lines/cmp@+53.1:is fence is not None
_md_lines/cmp@+58.1:is-not m is None
_md_lines/cmp@+63.1:eq c != -1
_md_lines/cmp@+63.1:lt c != -1
_md_lines/cmp@+63.1:gt c != -1
_md_lines/cmp@+66.1:not-in MD_CLOSE in lines[x]
_md_lines/cmp@+67.1:is-not x is None
_md_lines/cmp@+71.1:is end is not None
_md_lines/cmp@+77.1:is char is not None
_md_lines/np@+45.1:hand re.fullmatch argument is not a str literal
_md_lines/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
NOT LISTED other-call 18
NOT LISTED subscript 9
NOT LISTED binop 13
NOT LISTED augassign 5
NOT LISTED int-constant 17
CONJUNCTS 18
exit 0
```
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py tests/test_md_comments.py scope_files; echo "exit $?"
scope_files/test@+4.1:negate ri.is_file()
scope_files/not@+10.1:drop not found
NOT LISTED other-call 6
NOT LISTED subscript 0
NOT LISTED binop 2
NOT LISTED augassign 1
NOT LISTED int-constant 0
CONJUNCTS 2
exit 0
```

Equivalences (04 E1-E7, each checked against the code as built; not run as rows):
equivalent: _fence_open/call@+3.1:to-match FENCE_OPEN ends `(.*)` with no re.S; `.` matches every character but LF and a `str.splitlines()` row never holds LF, so `.match` reaches the end of the row exactly when `.fullmatch` does (E1)
equivalent: _md_lines/cmp@+63.1:gt `c` is `str.find`'s result, -1 or an index >= 0, so `c > -1` equals `c != -1` for every input (E2)
equivalent: _md_inline/cmp@+12.2:le `k` is `str.find`'s result, -1 or >= 0, so `k <= -1` equals `k == -1` (E3)
equivalent: _md_inline/opnd@+12.3:drop when `k == -1` (no OPENER at or after i) the original appends each span verbatim and then `s[i:]`, while the mutant returns `kept + s[i:]` at once: same row, same None; when `k != -1` both read `t.start() < k` (E4)
equivalent: _md_inline/cmp@+12.3:le `s[t.start()]` is a backtick and `s[k]` is the first OPENER character, so `t.start() != k` always and `<=` equals `<` (E5)
equivalent: _md_inline/cmp@+16.1:le `k` is `str.find`'s result, so `k <= -1` equals `k == -1` (E6)
equivalent: _md_inline/cmp@+18.1:gt `c` is `str.find`'s result, so `c > -1` equals `c != -1` (E7)

NOT LISTED kinds with n > 0 (04's words, checked against the code as built):
- check_pipeline.py `_fence_open` (other-call 1, subscript 6, int-constant 6), `_para_end` (other-call 3), `_md_inline` (other-call 19, subscript 12, binop 12, int-constant 12), `_md_lines` (other-call 18, subscript 9, binop 13, augassign 5, int-constant 17): binop -> hand rows H1-H9 (H1 `p + 2`, H2 `k + 4`, H3a/H3b/H5 `+ 3`, H4 `- 4`, H6/H7 `- 1`, H8/H9 `j + 1`), all KILLED below; int-constant -> covered by the same hand rows (each changes the constant inside its binop), the rest none: loop bounds and slice ends, any change of which is an H-row or the RuntimeError bound; subscript, other-call, augassign -> none: indexing, helper calls and `j += 1`/`rows +=` counters; a dropped counter loops (ERROR, never scored); behaviour pinned by T1 rows. Hand rows H10-H13 (fence-before-comment order, backticks in a block, reading after the first span, rescan after a closer) are KILLED below as well.
- tests/test_md_comments.py `scope_files` (other-call 6, binop 2, augassign 1): 04 names no words for these (Deviation 4). Measured instead: the glob list they read is mutated by M15, M15b and M16 (KILLED); `root / RI` and `root / d` and `files += found` are not run as rows: none: any change to either path or dropping the `+=` leaves `scope_files(REPO)` without the files `test_scope_pins` counts (templates 8, .claude/agents 7, .claude/commands 2, work 1129, logs/audit 120, RI file), so that test fails for every such change; `ri.is_file()`, `append` and `glob` are keyed or behind keyed tests (sf01, sf02, M20).

Mutants (04 T7). Run at the build commit e2a7919 (code + this 05's build part, items 053/124) with `scripts/mutants.py` from the checkout (byte-equal to e2a7919: `git status --porcelain` was empty before each run and each run's CLEAN line says `0 lines`). Rows file per run `/tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-NN.json` and the cell file `/tmp/scratch/i2-142-r1-uhaqsjz1/gen/meta.json`, written by `/tmp/scratch/i2-142-r1-uhaqsjz1/gen/gen_rows.py e2a7919 /tmp/scratch/i2-142-r1-uhaqsjz1/gen`, which exits 1 unless each anchor occurs exactly once in its file at e2a7919 and differs from its replacement (it printed `rows 97 chunks 25 callA chunks 22`, exit 0); every mutated file was also compiled with the builtin `compile()` first (all compiled). Call A (`--paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`, 43 ids): one row per printed check_pipeline key (12 + 12 + 39 + 18 = 81) less E1-E7 = 74, plus hand rows H1, H2, H3a, H3b, H4-H13 (14). The two `np@BLOCK_OPEN.1:hand` keys (`_para_end`, `_md_lines`) and the two `np@ATX.1:hand` keys (`_para_end`, `_md_inline`) name one module regex each, so each pair runs the same mutation as two rows. Call B (`--paths tests/test_md_comments.py`, 57 ids): the 2 `scope_files` keys and M15, M15b, M16, M17, M18, M19, M20. `swap` is `and` <-> `or` and `drop` removes one operand of the BoolOp. Container worker restarts kill commands over about 10 minutes, so the rows ran as 25 runner runs of at most 4 rows, one per command, each with its own BASE and its own `Mutant base:` / `Mutant rows:` pair and table. The tables are made from the runner output by `/tmp/scratch/i2-142-r1-uhaqsjz1/gen/mktable.py 25`, which also checks that each 04-named killer is in that row's failed set (column 5; it printed `CHECK ALL KILLED BY 04 KILLER 97`). Every call-A BASE is `43 ids | e2a791912154 | 43 passed, 0 skipped`; every call-B BASE is `57 ids | e2a791912154 | 57 passed, 0 skipped`. Result: all 97 rows KILLED, 0 SURVIVED, 0 ERROR. Killer ids in column 5: `F<n>` is `test_md_lines_comment_rules[F<n>]` (F1's id is `F1 reconstructed (138/06 L190)`); call B: `R` test_repo_markdown_comments_closed, `NR` test_missing_inputs[no_ri_file], `SP` test_scope_pins, `RP` test_scan_paths_names_relative_path, `RC` test_reopen_counts_two_openers, `RS` test_scan_fixture[reopen_short], `MD` test_missing_inputs[missing_dir].

Each run's env line is the runner's `ENV True <prefix>` line (in the fences); the runner command itself carried the env line pasted above (`True /tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_`).

Run 01, call A (09:34:46 to 09:35:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-01.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01/tmp5ybnv937/pyc-base-qymxpekz
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
fo01 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01/tmp5ybnv937/pyc-0-4qmm83q4
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo02 KILLED | 40 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01/tmp5ybnv937/pyc-1-0mi9xpc5
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo03 KILLED | 40 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01/tmp5ybnv937/pyc-2-1mbya4wq
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo04 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-01/tmp5ybnv937/pyc-3-xoyodqdb
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fence_open/call@+3.1:to-search | fo01 | `FENCE_OPEN.fullmatch` -> `.search` | KILLED 1 of 43 | F24: yes | test_md_lines_comment_rules[F24] |
| _fence_open/and@+4.1:swap | fo02 | `m and not (...)` -> `m or not (...)` | KILLED 40 of 43 | F34: yes | 40 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _fence_open/opnd@+4.1:drop | fo03 | drop `m` | KILLED 40 of 43 | F1: yes | 40 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _fence_open/opnd@+4.2:drop | fo04 | drop `not (...)` | KILLED 1 of 43 | F34: yes | test_md_lines_comment_rules[F34] |

Run 02, call A (09:35:47 to 09:36:08 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-02.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02/tmpii465n5r/pyc-base-67f842m2
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
fo05 KILLED | 7 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02/tmpii465n5r/pyc-0-tni6t_4u
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo06 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02/tmpii465n5r/pyc-1-92jh3lai
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo07 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02/tmpii465n5r/pyc-2-j4a4bk07
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo08 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-02/tmpii465n5r/pyc-3-u_xcgz0j
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fence_open/not@+4.1:drop | fo05 | `not (...)` -> `(...)` | KILLED 7 of 43 | F6: yes | 7 ids, first test_md_lines_comment_rules[F14], test_md_lines_comment_rules[F25] (whole list in the fence) |
| _fence_open/and@+4.2:swap | fo06 | inner `and` -> `or` | KILLED 6 of 43 | F6: yes | 6 ids, first test_md_lines_comment_rules[F14], test_md_lines_comment_rules[F25] (whole list in the fence) |
| _fence_open/opnd@+4.3:drop | fo07 | drop `m[1][0] == "`"` | KILLED 1 of 43 | F35: yes | test_md_lines_comment_rules[F35] |
| _fence_open/cmp@+4.1:ne | fo08 | `==` -> `!=` | KILLED 2 of 43 | F34: yes | test_md_lines_comment_rules[F34], test_md_lines_comment_rules[F35] |

Run 03, call A (09:36:08 to 09:36:32 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-03.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03/tmpg6pcjif4/pyc-base-1p_prbqi
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
fo09 KILLED | 5 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03/tmpg6pcjif4/pyc-0-pb54zrmb
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo10 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03/tmpg6pcjif4/pyc-1-xlw8_fci
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
fo11 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03/tmpg6pcjif4/pyc-2-y_44jqoj
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe01 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-03/tmpg6pcjif4/pyc-3-oe3bu3ar
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _fence_open/opnd@+4.4:drop | fo09 | drop `"`" in m[2]` | KILLED 5 of 43 | F6: yes | 5 ids, first test_md_lines_comment_rules[F14], test_md_lines_comment_rules[F25] (whole list in the fence) |
| _fence_open/cmp@+4.2:not-in | fo10 | `in` -> `not in` | KILLED 6 of 43 | F6: yes | 6 ids, first test_md_lines_comment_rules[F14], test_md_lines_comment_rules[F25] (whole list in the fence) |
| _fence_open/np@FENCE_OPEN.1:hand | fo11 | FENCE_OPEN ` {0,3}` -> ` {0,2}` | KILLED 1 of 43 | F25: yes | test_md_lines_comment_rules[F25] |
| _para_end/or@+3.1:swap | pe01 | each `or` -> `and` | KILLED 6 of 43 | F5: yes | 6 ids, first test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F14] (whole list in the fence) |

Run 04, call A (09:36:32 to 09:36:53 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-04.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04/tmphpm4v_u9/pyc-base-o1pl7tnp
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
pe02 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04/tmphpm4v_u9/pyc-0-5hsfowo2
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe03 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04/tmphpm4v_u9/pyc-1-i5omni2o
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe04 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04/tmphpm4v_u9/pyc-2-67w64hdl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe05 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-04/tmphpm4v_u9/pyc-3-7q9phcqk
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _para_end/opnd@+3.1:drop | pe02 | drop `not line.strip(...)` | KILLED 1 of 43 | F5: yes | test_md_lines_comment_rules[F5] |
| _para_end/not@+3.1:drop | pe03 | `not line.strip(...)` -> `line.strip(...)` | KILLED 6 of 43 | F2: yes | 6 ids, first test_md_lines_comment_rules[F20], test_md_lines_comment_rules[F23] (whole list in the fence) |
| _para_end/opnd@+3.2:drop | pe04 | drop `_fence_open(line)` | KILLED 1 of 43 | F14: yes | test_md_lines_comment_rules[F14] |
| _para_end/opnd@+3.3:drop | pe05 | drop `BLOCK_OPEN.match(line)` | KILLED 1 of 43 | F17: yes | test_md_lines_comment_rules[F17] |

Run 05, call A (09:36:53 to 09:37:13 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-05.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05/tmpnkfhbc0x/pyc-base-2i_75hhx
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
pe06 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05/tmpnkfhbc0x/pyc-0-e2qw7e7q
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe07 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05/tmpnkfhbc0x/pyc-1-96u49tgb
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe08 KILLED | 3 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05/tmpnkfhbc0x/pyc-2-xw8fcv3v
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe09 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-05/tmpnkfhbc0x/pyc-3-34la4gcl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _para_end/call@+3.1:to-fullmatch | pe06 | `BLOCK_OPEN.match` -> `.fullmatch` | KILLED 1 of 43 | F17: yes | test_md_lines_comment_rules[F17] |
| _para_end/call@+3.1:to-search | pe07 | `BLOCK_OPEN.match` -> `.search` | KILLED 1 of 43 | F20: yes | test_md_lines_comment_rules[F20] |
| _para_end/opnd@+3.4:drop | pe08 | drop `ATX.match(line)` | KILLED 3 of 43 | F13: yes | test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F21], test_md_lines_comment_rules[F22] |
| _para_end/call@+3.2:to-fullmatch | pe09 | `ATX.match` -> `.fullmatch` | KILLED 2 of 43 | F13: yes | test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F22] |

Run 06, call A (09:37:14 to 09:37:36 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-06.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06/tmp8owvpix1/pyc-base-uq7bwvh3
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
pe10 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06/tmp8owvpix1/pyc-0-xr33veip
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe11 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06/tmp8owvpix1/pyc-1-n6qtt7c_
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
pe12 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06/tmp8owvpix1/pyc-2-igt8uhgw
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi01 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-06/tmp8owvpix1/pyc-3-e9bcdb6_
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _para_end/call@+3.2:to-search | pe10 | `ATX.match` -> `.search` | KILLED 2 of 43 | F20: yes | test_md_lines_comment_rules[F20], test_md_lines_comment_rules[F23] |
| _para_end/np@BLOCK_OPEN.1:hand | pe11 | BLOCK_OPEN ` {0,3}` -> ` {0,2}` | KILLED 1 of 43 | F18: yes | test_md_lines_comment_rules[F18] |
| _para_end/np@ATX.1:hand | pe12 | ATX ` {0,3}` -> ` {0,4}` | KILLED 1 of 43 | F23: yes | test_md_lines_comment_rules[F23] |
| _md_inline/call@+11.1:to-fullmatch | mi01 | `TICKS.search` -> `.fullmatch` | KILLED 6 of 43 | F1: yes | 6 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |

Run 07, call A (09:37:36 to 09:38:23 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-07.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07/tmp6s3yf8wx/pyc-base-5u7gd_3a
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi02 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07/tmp6s3yf8wx/pyc-0-1i86vppm
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi03 KILLED | 37 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07/tmp6s3yf8wx/pyc-1-w9i6kzx8
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi04 KILLED | 37 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07/tmp6s3yf8wx/pyc-2-xxe93sv4
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi05 KILLED | 35 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-07/tmp6s3yf8wx/pyc-3-xbjy7wna
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/call@+11.1:to-match | mi02 | `TICKS.search` -> `.match` | KILLED 2 of 43 | F1: yes | test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_readers_on_f1_f11 |
| _md_inline/and@+12.1:swap | mi03 | `and` -> `or` (crash) | KILLED 37 of 43 | F1: yes | 37 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_inline/opnd@+12.1:drop | mi04 | drop `t is not None` (crash) | KILLED 37 of 43 | F1: yes | 37 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_inline/cmp@+12.1:is | mi05 | `is not` -> `is` (crash) | KILLED 35 of 43 | F1: yes | 35 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |

Run 08, call A (09:38:24 to 09:38:43 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-08.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08/tmpwgdierl7/pyc-base-obu6iic2
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi06 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08/tmpwgdierl7/pyc-0-4utsoe94
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi07 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08/tmpwgdierl7/pyc-1-afmwuo1w
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi08 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08/tmpwgdierl7/pyc-2-ozbfx7k9
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi09 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-08/tmpwgdierl7/pyc-3-jo5mbvns
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/opnd@+12.2:drop | mi06 | drop `(k == -1 or ...)` | KILLED 1 of 43 | F16: yes | test_md_lines_comment_rules[F16] |
| _md_inline/or@+12.1:swap | mi07 | `or` -> `and` | KILLED 6 of 43 | F1: yes | 6 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |
| _md_inline/cmp@+12.2:ne | mi08 | `==` -> `!=` | KILLED 1 of 43 | F16: yes | test_md_lines_comment_rules[F16] |
| _md_inline/cmp@+12.2:ge | mi09 | `==` -> `>=` | KILLED 1 of 43 | F16: yes | test_md_lines_comment_rules[F16] |

Run 09, call A (09:38:43 to 09:39:05 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-09.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09/tmpn06b03_p/pyc-base-c901sllc
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi10 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09/tmpn06b03_p/pyc-0-mn3u_knc
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi11 KILLED | 7 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09/tmpn06b03_p/pyc-1-957ezl6m
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi12 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09/tmpn06b03_p/pyc-2-sdgwdimm
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi13 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-09/tmpn06b03_p/pyc-3-93zhgnry
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/opnd@+12.4:drop | mi10 | drop `t.start() < k` | KILLED 6 of 43 | F1: yes | 6 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |
| _md_inline/cmp@+12.3:ge | mi11 | `<` -> `>=` | KILLED 7 of 43 | F1: yes | 7 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |
| _md_inline/cmp@+13.1:ne | mi12 | `==` -> `!=` | KILLED 6 of 43 | F3: yes | 6 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |
| _md_inline/cmp@+13.1:le | mi13 | `==` -> `<=` | KILLED 1 of 43 | F31: yes | test_md_lines_comment_rules[F31] |

Run 10, call A (09:39:05 to 09:39:35 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-10.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10/tmp6v3tburx/pyc-base-2f3xt7s0
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi14 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10/tmp6v3tburx/pyc-0-6_p7nyu9
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi15 KILLED | 15 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10/tmp6v3tburx/pyc-1-ly0p9b6m
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi16 KILLED | 36 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10/tmp6v3tburx/pyc-2-sbf7ukwk
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi17 KILLED | 10 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-10/tmp6v3tburx/pyc-3-7a9fpa_q
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/cmp@+13.1:ge | mi14 | `==` -> `>=` | KILLED 1 of 43 | F32: yes | test_md_lines_comment_rules[F32] |
| _md_inline/cmp@+14.1:is-not | mi15 | `is None` -> `is not None` | KILLED 15 of 43 | F1: yes | 15 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_inline/cmp@+16.1:ne | mi16 | `==` -> `!=` (RuntimeError) | KILLED 36 of 43 | F1: yes | 36 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_inline/cmp@+16.1:ge | mi17 | `==` -> `>=` | KILLED 10 of 43 | F10: yes | 10 ids, first test_md_lines_comment_rules[F10], test_md_lines_comment_rules[F15] (whole list in the fence) |

Run 11, call A (09:39:35 to 09:40:00 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-11.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11/tmppsclu0yw/pyc-base-2ozrg3jx
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi18 KILLED | 21 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11/tmppsclu0yw/pyc-0-5shuq8ih
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi19 KILLED | 4 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11/tmppsclu0yw/pyc-1-bsy72xzm
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi20 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11/tmppsclu0yw/pyc-2-cje4kwpl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi21 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-11/tmppsclu0yw/pyc-3-72spyjtu
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/cmp@+18.1:eq | mi18 | `!=` -> `==` | KILLED 21 of 43 | F10: yes | 21 ids, first test_md_lines_comment_rules[F10], test_md_lines_comment_rules[F13] (whole list in the fence) |
| _md_inline/cmp@+18.1:lt | mi19 | `!=` -> `<` | KILLED 4 of 43 | F10: yes | 4 ids, first test_md_lines_comment_rules[F10], test_md_lines_comment_rules[F15] (whole list in the fence) |
| _md_inline/call@+21.1:to-fullmatch | mi20 | `ATX.match(s)` -> `.fullmatch` | KILLED 1 of 43 | F26: yes | test_md_lines_comment_rules[F26] |
| _md_inline/call@+21.1:to-search | mi21 | `ATX.match(s)` -> `.search` | KILLED 1 of 43 | F28: yes | test_md_lines_comment_rules[F28] |

Run 12, call A (09:40:00 to 09:40:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-12.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12/tmphh17mkvh/pyc-base-vopszxhw
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi22 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12/tmphh17mkvh/pyc-0-fhs4srzm
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi23 KILLED | 5 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12/tmphh17mkvh/pyc-1-hk_o5blt
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi24 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12/tmphh17mkvh/pyc-2-29x2fk_q
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi25 KILLED | 9 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-12/tmphh17mkvh/pyc-3-0wzlkcpd
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/or@+22.1:swap | mi22 | `or` -> `and` | KILLED 6 of 43 | F2: yes | 6 ids, first test_md_lines_comment_rules[F20], test_md_lines_comment_rules[F23] (whole list in the fence) |
| _md_inline/opnd@+22.1:drop | mi23 | drop `_para_end(lines[x])` | KILLED 5 of 43 | F5: yes | 5 ids, first test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F14] (whole list in the fence) |
| _md_inline/opnd@+22.2:drop | mi24 | drop `MD_CLOSE in lines[x]` | KILLED 6 of 43 | F2: yes | 6 ids, first test_md_lines_comment_rules[F20], test_md_lines_comment_rules[F23] (whole list in the fence) |
| _md_inline/cmp@+22.1:not-in | mi25 | `in` -> `not in` | KILLED 9 of 43 | F2: yes | 9 ids, first test_md_lines_comment_rules[F20], test_md_lines_comment_rules[F23] (whole list in the fence) |

Run 13, call A (09:40:25 to 09:40:53 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-13.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13/tmpmm27s9x2/pyc-base-6jbw857o
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi26 KILLED | 11 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13/tmpmm27s9x2/pyc-0-fv26p8rv
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi27 KILLED | 4 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13/tmpmm27s9x2/pyc-1-46mho106
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi28 KILLED | 10 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13/tmpmm27s9x2/pyc-2-o6v5315t
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi29 KILLED | 7 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-13/tmpmm27s9x2/pyc-3-6di6pqbw
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/and@+23.1:swap | mi26 | `and` -> `or` | KILLED 11 of 43 | F5: yes | 11 ids, first test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F14] (whole list in the fence) |
| _md_inline/opnd@+23.1:drop | mi27 | drop `x is not None` (crash) | KILLED 4 of 43 | F33: yes | 4 ids, first test_md_lines_comment_rules[F26], test_md_lines_comment_rules[F33] (whole list in the fence) |
| _md_inline/cmp@+23.1:is | mi28 | `is not` -> `is` | KILLED 10 of 43 | F2: yes | 10 ids, first test_md_lines_comment_rules[F20], test_md_lines_comment_rules[F23] (whole list in the fence) |
| _md_inline/opnd@+23.2:drop | mi29 | drop `not _para_end(lines[x])` | KILLED 7 of 43 | F5: yes | 7 ids, first test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F14] (whole list in the fence) |

Run 14, call A (09:40:53 to 09:41:41 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-14.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14/tmprce__x6k/pyc-base-b_bee7zf
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi30 KILLED | 13 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14/tmprce__x6k/pyc-0-m923o6z0
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi31 KILLED | 37 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14/tmprce__x6k/pyc-1-z4u577qc
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi32 KILLED | 37 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14/tmprce__x6k/pyc-2-4nqf0fq2
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
mi33 KILLED | 37 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-14/tmprce__x6k/pyc-3-jt_mgwcs
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/not@+23.1:drop | mi30 | `not _para_end(...)` -> `_para_end(...)` | KILLED 13 of 43 | F2: yes | 13 ids, first test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F14] (whole list in the fence) |
| _md_inline/re@TICKS.1:drop | mi31 | TICKS `` `+ `` -> empty (RuntimeError) | KILLED 37 of 43 | F1: yes | 37 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_inline/re@TICKS.1:star | mi32 | TICKS `` `+ `` -> `` `* `` (RuntimeError) | KILLED 37 of 43 | F1: yes | 37 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_inline/re@TICKS.1:opt | mi33 | TICKS `` `+ `` -> `` `? `` (RuntimeError) | KILLED 37 of 43 | F1: yes | 37 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |

Run 15, call A (09:41:41 to 09:42:23 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-15.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15/tmpf_iu48sp/pyc-base-jsi9v25c
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
mi34 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15/tmpf_iu48sp/pyc-0-uittab9k
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml01 KILLED | 39 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15/tmpf_iu48sp/pyc-1-fc7j6ob2
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml02 KILLED | 43 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15/tmpf_iu48sp/pyc-2-ic6gxg0p
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml03 KILLED | 43 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-15/tmpf_iu48sp/pyc-3-ikf542gy
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_inline/np@ATX.1:hand | mi34 | ATX ` {0,3}` -> ` {0,4}` | KILLED 1 of 43 | F23: yes | test_md_lines_comment_rules[F23] |
| _md_lines/cmp@+42.1:le | ml01 | `<` -> `<=` (IndexError) | KILLED 39 of 43 | F1: yes | 39 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_lines/cmp@+42.1:ge | ml02 | `<` -> `>=` (no rows) | KILLED 43 of 43 | F1: yes | 43 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_lines/cmp@+44.1:is | ml03 | `is not` -> `is` (crash) | KILLED 43 of 43 | F1: yes | 43 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |

Run 16, call A (09:42:23 to 09:42:42 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-16.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16/tmport3tc2y/pyc-base-9bkce9b1
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
ml04 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16/tmport3tc2y/pyc-0-g4_0_1e2
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml05 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16/tmport3tc2y/pyc-1-fip_7obl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml06 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16/tmport3tc2y/pyc-2-j8xnh8gd
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml07 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-16/tmport3tc2y/pyc-3-s2v97poe
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_lines/call@+45.1:to-match | ml04 | `re.fullmatch` -> `re.match` | KILLED 1 of 43 | F29: yes | test_md_lines_comment_rules[F29] |
| _md_lines/call@+45.1:to-search | ml05 | `re.fullmatch` -> `re.search` | KILLED 1 of 43 | F29: yes | test_md_lines_comment_rules[F29] |
| _md_lines/np@+45.1:hand | ml06 | closer `{{{n},}}` -> `{{3,}}` | KILLED 1 of 43 | F30: yes | test_md_lines_comment_rules[F30] |
| _md_lines/call@+52.1:to-fullmatch | ml07 | `BLOCK_OPEN.match` -> `.fullmatch` | KILLED 6 of 43 | F9: yes | 6 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_comment_rules[F12] (whole list in the fence) |

Run 17, call A (09:42:42 to 09:43:23 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-17.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17/tmp2br89_ql/pyc-base-weoqytnm
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
ml08 KILLED | 18 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17/tmp2br89_ql/pyc-0-mqatuqcz
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml09 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17/tmp2br89_ql/pyc-1-dijlqb_9
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml10 KILLED | 43 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17/tmp2br89_ql/pyc-2-ic5951do
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml11 KILLED | 40 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-17/tmp2br89_ql/pyc-3-qx48fso4
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_lines/call@+52.1:to-search | ml08 | `BLOCK_OPEN.match` -> `.search` | KILLED 18 of 43 | F13: yes | 18 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |
| _md_lines/np@BLOCK_OPEN.1:hand | ml09 | BLOCK_OPEN ` {0,3}` -> ` {0,2}` | KILLED 1 of 43 | F18: yes | test_md_lines_comment_rules[F18] |
| _md_lines/cmp@+53.1:is | ml10 | `is not` -> `is` (crash) | KILLED 43 of 43 | F1: yes | 43 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_lines/cmp@+58.1:is-not | ml11 | `is` -> `is not` (crash) | KILLED 40 of 43 | F1: yes | 40 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |

Run 18, call A (09:43:23 to 09:43:47 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-18.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18/tmp2iqjoleo/pyc-base-tt8jb5b4
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
ml12 KILLED | 10 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18/tmp2iqjoleo/pyc-0-0qb2m98e
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml13 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18/tmp2iqjoleo/pyc-1-3ih1__df
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml14 KILLED | 6 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18/tmp2iqjoleo/pyc-2-8fekx96n
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml15 KILLED | 8 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-18/tmp2iqjoleo/pyc-3-rk850cg6
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_lines/cmp@+63.1:eq | ml12 | `!=` -> `==` | KILLED 10 of 43 | F12: yes | 10 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_comment_rules[F11] (whole list in the fence) |
| _md_lines/cmp@+63.1:lt | ml13 | `!=` -> `<` | KILLED 2 of 43 | F12: yes | test_md_lines_comment_rules[F12], test_md_lines_comment_rules[F17] |
| _md_lines/cmp@+66.1:not-in | ml14 | `in` -> `not in` | KILLED 6 of 43 | F11: yes | 6 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_comment_rules[F11] (whole list in the fence) |
| _md_lines/cmp@+67.1:is-not | ml15 | `is` -> `is not` | KILLED 8 of 43 | F11: yes | 8 ids, first test_md_lines_comment_rules[F11], test_md_lines_comment_rules[F18] (whole list in the fence) |

Run 19, call A (09:43:47 to 09:44:20 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-19.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19/tmpgeimf172/pyc-base-_xisjhxh
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
ml16 KILLED | 37 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19/tmpgeimf172/pyc-0-iff3o27v
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ml17 KILLED | 40 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19/tmpgeimf172/pyc-1-n3bmha_b
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F1 reconstructed (138/06 L190)]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F19]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F24]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F26]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F29]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F30]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F31]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F32]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F33]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F39]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F3]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F40]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H1 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19/tmpgeimf172/pyc-2-pt2yfyxv
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H2 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-19/tmpgeimf172/pyc-3-_w7kj52u
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F37]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| _md_lines/cmp@+71.1:is | ml16 | `is not` -> `is` | KILLED 37 of 43 | F2: yes | 37 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| _md_lines/cmp@+77.1:is | ml17 | `is not` -> `is` (open flag) | KILLED 40 of 43 | F1: yes | 40 ids, first test_md_lines_comment_rules[F1 reconstructed (138/06 L190)], test_md_lines_comment_rules[F10] (whole list in the fence) |
| H1 | H1 | `p + 2` -> `p + 4` | KILLED 1 of 43 | F12: yes | test_md_lines_comment_rules[F12] |
| H2 | H2 | `s.find(MD_CLOSE, k + 4)` -> `k + 2` | KILLED 2 of 43 | F27: yes | test_md_lines_comment_rules[F27], test_md_lines_comment_rules[F37] |

Run 20, call A (09:44:20 to 09:44:42 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-20.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20/tmpund33qc9/pyc-base-uq50ali_
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
H3a KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20/tmpund33qc9/pyc-0-6idovk3h
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H3b KILLED | 9 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20/tmpund33qc9/pyc-1-5ps7ckjl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H4 KILLED | 9 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20/tmpund33qc9/pyc-2-ihzghxaj
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F12]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H5 KILLED | 4 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-20/tmpund33qc9/pyc-3-ctu2fusl
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F15]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F16]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F27]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| H3a | H3a | block call `c + 3` -> `c + 2` | KILLED 2 of 43 | F12: yes | test_md_lines_comment_rules[F12], test_md_lines_comment_rules[F17] |
| H3b | H3b | `end[1] + 3` -> `end[1] + 2` | KILLED 9 of 43 | F7: yes | 9 ids, first test_md_lines_comment_rules[F11], test_md_lines_comment_rules[F20] (whole list in the fence) |
| H4 | H4 | `m.end() - 4` -> `m.end() - 3` | KILLED 9 of 43 | F18: yes | 9 ids, first test_md_lines_comment_rules[F11], test_md_lines_comment_rules[F12] (whole list in the fence) |
| H5 | H5 | `_md_inline` `c + 3` -> `c + 2` | KILLED 4 of 43 | F10: yes | 4 ids, first test_md_lines_comment_rules[F10], test_md_lines_comment_rules[F15] (whole list in the fence) |

Run 21, call A (09:44:42 to 09:45:02 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-21.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21/tmphxg1hxw7/pyc-base-m8s_th88
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
H6 KILLED | 4 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21/tmphxg1hxw7/pyc-0-w4o_j9qc
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F18]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F34]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F36]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F9]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H7 KILLED | 11 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21/tmphxg1hxw7/pyc-1-8jr8nu1f
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F11]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F23]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
    FAILED tests.test_pipeline_check::test_md_lines_readers_on_f1_f11
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H8 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21/tmphxg1hxw7/pyc-2-37s8jbxr
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H9 KILLED | 9 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-21/tmphxg1hxw7/pyc-3-wuxfjc62
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F13]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F14]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F17]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F20]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F21]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F22]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F28]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F38]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F5]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| H6 | H6 | `len(lines) - j - 1` -> `len(lines) - j` | KILLED 4 of 43 | F9: yes | 4 ids, first test_md_lines_comment_rules[F18], test_md_lines_comment_rules[F34] (whole list in the fence) |
| H7 | H7 | `end[0] - j - 1` -> `end[0] - j` | KILLED 11 of 43 | F11: yes | 11 ids, first test_md_lines_keeps_line_numbers, test_md_lines_comment_rules[F11] (whole list in the fence) |
| H8 | H8 | `_md_lines` `range(j + 1,` -> `range(j + 2,` | KILLED 1 of 43 | F8: yes | test_md_lines_comment_rules[F8] |
| H9 | H9 | `_md_inline` `range(j + 1,` -> `range(j + 2,` | KILLED 9 of 43 | F20: yes | 9 ids, first test_md_lines_comment_rules[F13], test_md_lines_comment_rules[F14] (whole list in the fence) |

Run 22, call A (09:45:02 to 09:45:25 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-22.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22 --timeout 300 --paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE scripts/check_pipeline.py sha256 defc5957a485c51dc515748bfa7b721a939b9677448b9db38e1c1f8268981c31 == e2a791912154:scripts/check_pipeline.py
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
FILE tests/test_pipeline_check.py sha256 39968d51af9ebfa1deac4bc0d3a2ed0292e848636e299f3c8ea10ff101414c0a == e2a791912154:tests/test_pipeline_check.py
CLEAN 0 lines
SELECT tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22/tmp1ip64zki/pyc-base-equvhjk7
BASE exit 0 | 43 ids | e2a791912154 | 43 passed, 0 skipped
H10 KILLED | 3 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22/tmp1ip64zki/pyc-0-wgabo3q7
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F25]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F35]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F6]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H11 KILLED | 2 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22/tmp1ip64zki/pyc-1-0hbwkw6r
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F7]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F8]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H12 KILLED | 3 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22/tmp1ip64zki/pyc-2-n9nmpogk
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F2]
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F4]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
H13 KILLED | 1 failed of 43 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-22/tmp1ip64zki/pyc-3-hqhr3zt2
    FAILED tests.test_pipeline_check::test_md_lines_comment_rules[F10]
RESTORED scripts/check_pipeline.py sha256 defc5957a485
ROWS 4
mutants exit 0
```

Mutant base: 43 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| H10 | H10 | `if char is not None:` -> `... and not BLOCK_OPEN.match(line):` | KILLED 3 of 43 | F6: yes | test_md_lines_comment_rules[F25], test_md_lines_comment_rules[F35], test_md_lines_comment_rules[F6] |
| H11 | H11 | block closer search skips lines with a backtick | KILLED 2 of 43 | F8: yes | test_md_lines_comment_rules[F7], test_md_lines_comment_rules[F8] |
| H12 | H12 | span branch -> `return kept + s[i:], None` | KILLED 3 of 43 | F10: yes | test_md_lines_comment_rules[F10], test_md_lines_comment_rules[F2], test_md_lines_comment_rules[F4] |
| H13 | H13 | same-line close -> `return kept + s[i:k], None` | KILLED 1 of 43 | F10: yes | test_md_lines_comment_rules[F10] |

Run 23, call B (09:45:25 to 09:45:42 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-23.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23 --timeout 300 --paths tests/test_md_comments.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
CLEAN 0 lines
SELECT tests/test_md_comments.py
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23/tmpe9v_8j52/pyc-base-z2rjcsa0
BASE exit 0 | 57 ids | e2a791912154 | 57 passed, 0 skipped
sf01 KILLED | 10 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23/tmpe9v_8j52/pyc-0-150fixs5
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_md_comments::test_missing_inputs[empty_audit]
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[empty_work]
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
    FAILED tests.test_md_comments::test_missing_inputs[no_ri_file]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
sf02 KILLED | 10 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23/tmpe9v_8j52/pyc-1-hrweannm
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_md_comments::test_missing_inputs[empty_audit]
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[empty_work]
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
    FAILED tests.test_md_comments::test_missing_inputs[no_ri_file]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
M15 KILLED | 4 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23/tmpe9v_8j52/pyc-2-jrgebtpl
    FAILED tests.test_md_comments::test_missing_inputs[empty_work]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
M15b KILLED | 9 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-23/tmpe9v_8j52/pyc-3-e_rlltf3
    FAILED tests.test_md_comments::test_md_lines_agrees_with_comment_scan
    FAILED tests.test_md_comments::test_md_lines_keeps_line_numbers
    FAILED tests.test_md_comments::test_missing_inputs[empty_audit]
    FAILED tests.test_md_comments::test_missing_inputs[empty_dir]
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
    FAILED tests.test_md_comments::test_missing_inputs[no_ri_file]
    FAILED tests.test_md_comments::test_repo_markdown_comments_closed
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
ROWS 4
mutants exit 0
```

Mutant base: 57 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| scope_files/test@+4.1:negate | sf01 | `if ri.is_file():` -> `if not ri.is_file():` | KILLED 10 of 57 | R NR: yes | 10 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| scope_files/not@+10.1:drop | sf02 | `if not found:` -> `if found:` | KILLED 10 of 57 | R: yes | 10 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |
| M15 | M15 | drop `("work", "*/*.md")` | KILLED 4 of 57 | SP: yes | 4 ids, first test_missing_inputs[empty_work], test_repo_markdown_comments_closed (whole list in the fence) |
| M15b | M15b | `"*/*.md"` -> `"*.md"` | KILLED 9 of 57 | R: yes | 9 ids, first test_md_lines_agrees_with_comment_scan, test_md_lines_keeps_line_numbers (whole list in the fence) |

Run 24, call B (09:45:46 to 09:45:59 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-24.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24 --timeout 300 --paths tests/test_md_comments.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
CLEAN 0 lines
SELECT tests/test_md_comments.py
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24/tmpfu4aqcqo/pyc-base-a0vut_ao
BASE exit 0 | 57 ids | e2a791912154 | 57 passed, 0 skipped
M16 KILLED | 3 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24/tmpfu4aqcqo/pyc-0-kapeluvl
    FAILED tests.test_md_comments::test_missing_inputs[empty_audit]
    FAILED tests.test_md_comments::test_scope_ignores_worktrees
    FAILED tests.test_md_comments::test_scope_pins
RESTORED tests/test_md_comments.py sha256 4e86b7517004
M17 KILLED | 1 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24/tmpfu4aqcqo/pyc-1-9fqb_bx9
    FAILED tests.test_md_comments::test_scan_paths_names_relative_path
RESTORED tests/test_md_comments.py sha256 4e86b7517004
M18 KILLED | 1 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24/tmpfu4aqcqo/pyc-2-xw9ih3ya
    FAILED tests.test_md_comments::test_reopen_counts_two_openers
RESTORED tests/test_md_comments.py sha256 4e86b7517004
M19 KILLED | 1 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-24/tmpfu4aqcqo/pyc-3-v4odn5wo
    FAILED tests.test_md_comments::test_scan_fixture[reopen_short]
RESTORED tests/test_md_comments.py sha256 4e86b7517004
ROWS 4
mutants exit 0
```

Mutant base: 57 ids at e2a791912154
Mutant rows: 4

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M16 | M16 | drop `("logs/audit", "*.md")` | KILLED 3 of 57 | SP: yes | test_missing_inputs[empty_audit], test_scope_ignores_worktrees, test_scope_pins |
| M17 | M17 | `p.relative_to(root).as_posix()` -> `p.name` | KILLED 1 of 57 | RP: yes | test_scan_paths_names_relative_path |
| M18 | M18 | reopen `openers + 1` -> `openers` | KILLED 1 of 57 | RC: yes | test_reopen_counts_two_openers |
| M19 | M19 | reopen `k + 2` -> `k + 4` | KILLED 1 of 57 | RS: yes | test_scan_fixture[reopen_short] |

Run 25, call B (09:45:59 to 09:46:04 UTC): `PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/mutants.py --ref e2a7919 --rows /tmp/scratch/i2-142-r1-uhaqsjz1/gen/chunk-25.json --scratch /tmp/scratch/i2-142-r1-uhaqsjz1/mut-25 --timeout 300 --paths tests/test_md_comments.py`. Whole runner output:
```
SCRATCH created /tmp/scratch/i2-142-r1-uhaqsjz1/mut-25
REF e2a7919 = e2a791912154e02ab273808c94eafe588acda18a
FILE pyproject.toml sha256 2519b472e9aea7641dfab7cff0245e38d0bf669b81bc0f90836c7c0467db7e8f == e2a791912154:pyproject.toml
FILE tests/conftest.py sha256 c33c7fbfa49902d88bf357fec2dcef67b575fe7072a957b6e8b0ec5d95ceaa63 == e2a791912154:tests/conftest.py
FILE tests/test_md_comments.py sha256 4e86b7517004e4ef2419eccda48beca644ed7f31af30b49a3aaaeca31a607dc3 == e2a791912154:tests/test_md_comments.py
CLEAN 0 lines
SELECT tests/test_md_comments.py
ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-25/tmpeu9z9isb/pyc-base-jn44l4lu
BASE exit 0 | 57 ids | e2a791912154 | 57 passed, 0 skipped
M20 KILLED | 1 failed of 57 ids | ENV True /tmp/scratch/i2-142-r1-uhaqsjz1/mut-25/tmpeu9z9isb/pyc-0-c2ynzurs
    FAILED tests.test_md_comments::test_missing_inputs[missing_dir]
RESTORED tests/test_md_comments.py sha256 4e86b7517004
ROWS 1
mutants exit 0
```

Mutant base: 57 ids at e2a791912154
Mutant rows: 1

| Key or id | Runner id | Mutation | Outcome | 04 killer (in the failed set) | Failed (ids passing in BASE, from the runner) |
|---|---|---|---|---|---|
| M20 | M20 | `if not found:` -> `if not found and (root / d).is_dir():` | KILLED 1 of 57 | MD: yes | test_missing_inputs[missing_dir] |

Compound checks, `--check` of this 05 (run after the tables above were written):
```
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _fence_open --check work/142/05-build-report.md; echo "exit $?"
_fence_open/call@+3.1:to-match FENCE_OPEN.fullmatch(line)
_fence_open/call@+3.1:to-search FENCE_OPEN.fullmatch(line)
_fence_open/and@+4.1:swap m and not (m[1][0] == "`" and "`" in m[2])
_fence_open/opnd@+4.1:drop m
_fence_open/opnd@+4.2:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/not@+4.1:drop not (m[1][0] == "`" and "`" in m[2])
_fence_open/and@+4.2:swap m[1][0] == "`" and "`" in m[2]
_fence_open/opnd@+4.3:drop m[1][0] == "`"
_fence_open/cmp@+4.1:ne m[1][0] == "`"
_fence_open/opnd@+4.4:drop "`" in m[2]
_fence_open/cmp@+4.2:not-in "`" in m[2]
_fence_open/np@FENCE_OPEN.1:hand  {0,3}(`{3,}|~{3,})(.*) ({ at 1)
NOT LISTED other-call 1
NOT LISTED subscript 6
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 6
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _para_end --check work/142/05-build-report.md; echo "exit $?"
_para_end/or@+3.1:swap not line.strip(" \t") or _fence_open(line) or BLOCK_OPEN.match(line) or ATX.match(line)
_para_end/opnd@+3.1:drop not line.strip(" \t")
_para_end/not@+3.1:drop not line.strip(" \t")
_para_end/opnd@+3.2:drop _fence_open(line)
_para_end/opnd@+3.3:drop BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-fullmatch BLOCK_OPEN.match(line)
_para_end/call@+3.1:to-search BLOCK_OPEN.match(line)
_para_end/opnd@+3.4:drop ATX.match(line)
_para_end/call@+3.2:to-fullmatch ATX.match(line)
_para_end/call@+3.2:to-search ATX.match(line)
_para_end/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
_para_end/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 3
NOT LISTED subscript 0
NOT LISTED binop 0
NOT LISTED augassign 0
NOT LISTED int-constant 0
CONJUNCTS 12
CHECK 12 of 12 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _md_inline --check work/142/05-build-report.md; echo "exit $?"
_md_inline/call@+11.1:to-fullmatch TICKS.search(s, i)
_md_inline/call@+11.1:to-match TICKS.search(s, i)
_md_inline/and@+12.1:swap t is not None and (k == -1 or t.start() < k)
_md_inline/opnd@+12.1:drop t is not None
_md_inline/cmp@+12.1:is t is not None
_md_inline/opnd@+12.2:drop k == -1 or t.start() < k
_md_inline/or@+12.1:swap k == -1 or t.start() < k
_md_inline/opnd@+12.3:drop k == -1
_md_inline/cmp@+12.2:ne k == -1
_md_inline/cmp@+12.2:le k == -1
_md_inline/cmp@+12.2:ge k == -1
_md_inline/opnd@+12.4:drop t.start() < k
_md_inline/cmp@+12.3:le t.start() < k
_md_inline/cmp@+12.3:ge t.start() < k
_md_inline/cmp@+13.1:ne len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:le len(u[0]) == len(t[0])
_md_inline/cmp@+13.1:ge len(u[0]) == len(t[0])
_md_inline/cmp@+14.1:is-not close is None
_md_inline/cmp@+16.1:ne k == -1
_md_inline/cmp@+16.1:le k == -1
_md_inline/cmp@+16.1:ge k == -1
_md_inline/cmp@+18.1:eq (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:lt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/cmp@+18.1:gt (c := s.find(MD_CLOSE, k + 4)) != -1
_md_inline/call@+21.1:to-fullmatch ATX.match(s)
_md_inline/call@+21.1:to-search ATX.match(s)
_md_inline/or@+22.1:swap _para_end(lines[x]) or MD_CLOSE in lines[x]
_md_inline/opnd@+22.1:drop _para_end(lines[x])
_md_inline/opnd@+22.2:drop MD_CLOSE in lines[x]
_md_inline/cmp@+22.1:not-in MD_CLOSE in lines[x]
_md_inline/and@+23.1:swap x is not None and not _para_end(lines[x])
_md_inline/opnd@+23.1:drop x is not None
_md_inline/cmp@+23.1:is x is not None
_md_inline/opnd@+23.2:drop not _para_end(lines[x])
_md_inline/not@+23.1:drop not _para_end(lines[x])
_md_inline/re@TICKS.1:drop `+
_md_inline/re@TICKS.1:star `+
_md_inline/re@TICKS.1:opt `+
_md_inline/np@ATX.1:hand  {0,3}#{1,6}(?:[ \t]|$) ({ at 1)
NOT LISTED other-call 19
NOT LISTED subscript 12
NOT LISTED binop 12
NOT LISTED augassign 0
NOT LISTED int-constant 12
CONJUNCTS 39
CHECK 39 of 39 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py scripts/check_pipeline.py _md_lines --check work/142/05-build-report.md; echo "exit $?"
_md_lines/cmp@+42.1:le j < len(lines)
_md_lines/cmp@+42.1:ge j < len(lines)
_md_lines/cmp@+44.1:is char is not None
_md_lines/call@+45.1:to-match re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+45.1:to-search re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line)
_md_lines/call@+52.1:to-fullmatch BLOCK_OPEN.match(line)
_md_lines/call@+52.1:to-search BLOCK_OPEN.match(line)
_md_lines/cmp@+53.1:is fence is not None
_md_lines/cmp@+58.1:is-not m is None
_md_lines/cmp@+63.1:eq c != -1
_md_lines/cmp@+63.1:lt c != -1
_md_lines/cmp@+63.1:gt c != -1
_md_lines/cmp@+66.1:not-in MD_CLOSE in lines[x]
_md_lines/cmp@+67.1:is-not x is None
_md_lines/cmp@+71.1:is end is not None
_md_lines/cmp@+77.1:is char is not None
_md_lines/np@+45.1:hand re.fullmatch argument is not a str literal
_md_lines/np@BLOCK_OPEN.1:hand  {0,3}\x3c!-- ({ at 1)
NOT LISTED other-call 18
NOT LISTED subscript 9
NOT LISTED binop 13
NOT LISTED augassign 5
NOT LISTED int-constant 17
CONJUNCTS 18
CHECK 18 of 18 listed covered, 0 missing, 0 unknown
exit 0
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/scratch/i2-142-r1-uhaqsjz1/pyc-wt2sxnk_ python3 scripts/conjuncts.py tests/test_md_comments.py scope_files --check work/142/05-build-report.md; echo "exit $?"
scope_files/test@+4.1:negate ri.is_file()
scope_files/not@+10.1:drop not found
NOT LISTED other-call 6
NOT LISTED subscript 0
NOT LISTED binop 2
NOT LISTED augassign 1
NOT LISTED int-constant 0
CONJUNCTS 2
CHECK 2 of 2 listed covered, 0 missing, 0 unknown
exit 0
```


## Real-data effect (diff_reports output, pasted)
not required (`git diff --stat d89968e` lists only scripts/check_pipeline.py, tests/test_md_comments.py, tests/test_pipeline_check.py and work/142/05-build-report.md; no ccbot/realtest.py, TRIGGER file or data/real/ change)

## Deviations from plan
1. T3b exclusion list: 10 files, where 03/04 say "at most the 9 files" (Grep 2026-12-09). The 10th is `work/142/04-build-plan.md` itself: its Files 4 text quotes the splitlines-only string with a literal U+2028 and U+2029, and it was written after R3's Grep. The other 9 are exactly 03's list (096/03, 104/01, 104/03, 106/01, 106/03, 111/01, 117/05, 126/02, 126/06). The test asserts the reason for each and prints the list, so nothing is left out silently; the bound in 03/04 text is now 10. Per 04 Info rows a measured count that differs from 03's text goes back to R3: for R3, the count to record is 10 files (the 9 plus 142/04), cause named above; no code or test change follows from it.
2. `_md_lines` docstring: 04 Files 1 asks for 03 Decision 2's words; I copied R-a to R-g and G1-G7 from 03 and added each clause's fixture ids in brackets, R-e2 (C1) and G8 (C5) in 04's words, and, at the end, 04's "row n is line n" sentence. Where 03 says "(finding 6)" / "(finding 8)" / "as today's regex" I wrote the fixture ids instead, because those finding numbers point into 01 and "today" stops being true after this build. I3 can compare the docstring with 03 L77-82.
3. Plan items with no change from me: the code in 04 Files 1 is used byte for byte (I changed none of it), the 40 fixtures and their expected rows are 04 T1's exactly, and the red/green split is 04's 27/13.
4. `scope_files` NOT LISTED kinds (other-call 6, binop 2, augassign 1): 04's NOT LISTED words cover only the four check_pipeline functions. I wrote a measured reason for these in the Compound checks part (M15/M15b/M16 mutate the glob list; the two paths and `files += found` are pinned by `test_scope_pins`'s per-dir floors); they are not run as rows. I3 can probe them.

## Recurring issues checked
Read logs/recurring-issues.md first (200 lines). Open or ESCALATED entries checked against this build:
- RI-001 (ESCALATED): every count in this build is measured with its command: scope 1252 files / 20 openers (T4), pins 1129/120, the G7 list (10, Deviation 1), the effect totals (296 restored, 0 hidden, 68 kept empty, 34 files) and the 27/13 red split. No rule is assumed to have candidates.
- RI-014 (OPEN): T6 ran in this full clone (`--is-shallow-repository` false); old and new read the same git state, so (b) compares like with like.
- RI-016 (OPEN): mutants only through scripts/mutants.py `--ref <build sha>`, at a commit holding the build and this 05; selections fixed per call (below).
- RI-017 (OPEN, this item): this file holds no literal delimiter (C6); every paste that held one was passed through the sed named at the top. `tests/test_md_comments.py` now scans this file too.
- Also applied: RI-002 (no input is defaulted: missing dir/empty glob are messages, an unclosed inline OPENER is text, an unclosed block hides to the end, both pinned); RI-006 (every count copied from a command's output); RI-008 (walrus and f-strings only, 3.8+; compile test below); RI-012 (negatives F19, F23, F24, F28, F33, F37, F40 beside the positives); RI-013 (T6 whole-output diffs); RI-015 (bytecode guard on every manual run; env line above).
RI-001: ESCALATED, unchanged (no new occurrence; counts measured)
RI-014: OPEN, unchanged (full clone used)
RI-016: OPEN, unchanged (runner only, at the build sha)
RI-017: OPEN; guardrail built in 142 (work/ and logs/audit/ in scope, `_md_lines` reads comments as GitHub does); GUARDED when merged and the mutants below are killed on main
