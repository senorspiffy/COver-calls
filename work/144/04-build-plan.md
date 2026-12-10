# 04 Build plan - 144
Fit verdict: FIT WITH CHANGES

Fit check. Tooling and tests only: tests/test_conjuncts.py, tests/test_agent_tools.py, tests/test_pipeline_check.py and one docstring in scripts/check_pipeline.py. No ccbot/, config/, broker or order path, and no $3k-account rule or 001 rule the person follows is touched. Paper trading is unaffected. The plan follows 03's map with these changes:
- C1. The 03 step 6 and A1 135 mutants A-name and A-fieldfirst, and 03's new K6c, are defined here as guards that only run when the env variable `CC_144_PROBE` is set (no fixture sets it). The behaviour tests of `added_report` assert exact stdout, so an unguarded extra print would be killed by them at the parent too, and the row would not show the survivor that 144 must kill.
- C2. Step 6 also drops the `and node.args` skip from the walk in `test_added_docstrings`. Today a `print()` with no args is skipped silently, and 03's Missing inputs row says it must fail.
- C3. Step 7 gets exact docstring words (03 left this to I1) and the 8 exact clause phrases. The phrases avoid the backslash in the glob clause.
- C4. 03 decision 1's optional second T1 id (A1's original direction) is dropped. One killing id is enough, and 144 stays within the request (see Rule trace).
- C5. Build order: 143 is built first on this branch. 143 adds tests near `test_agent_texts_name_item_071` in tests/test_pipeline_check.py (work/143/03 step 5) and does not touch `test_added_docstrings`, `added_report`, conjuncts.py or test_agent_tools.py (Grep of work/143/03 and work/145/03, 2026-12-09). Every anchor below is text, not a line number. Line numbers quoted here are from the head as read on 2026-12-09, before 143's build. I2 re-reads each anchor on the head after 143 and checks that it occurs exactly once.

## Extra research (with sources)
1. f-string AST shapes (03 step 6, the removed F30). PEP 701 (3.12) says "The new grammar will preserve the Abstract Syntax Tree (AST) of the current implementation" (https://peps.python.org/pep-701/, fetched 2026-12-09). So JoinedStr / FormattedValue / Constant stay the node types on 3.11 and 3.13. This is information only. I2 still prints `ast.dump` of args[0] for the five named prints on python3.11 and python3, as 03 step 6 says. 3.10 is "not checked (not installed, RI-008)". A gh-106396 change for 3.12 (empty format spec gives an empty JoinedStr; https://www.python.org/pipermail/python-checkins/2023-July/183964.html) only touches `format_spec`, never `values[0]`, so it cannot change any shape this test reads.
2. Real-file count for the T1 window (RI-001). Grep over work/ on 2026-12-09: `^## (Test output|Tests re-run)\w` gives 0 matches, while `^## (Test output|Tests re-run)` matches real step files (for example work/148/05-build-report.md). So `\b` decides nothing in any real file today, and step 1 changes no real result. The count is re-runnable with the same Grep.
3. Edge case R3 missed (C2): `print()` with no args, and `print(*parts)`, are skipped or mis-joined by today's walk. Both now fail by shape. A print through an alias (`p = print`) or through `sys.stdout.write` is still outside the walk. These were 135's R-3, which is not in this request, so they are named as known gaps in the test docstring.
4. pytest `match` uses `re.search` on `str(excinfo.value)` (https://docs.pytest.org/en/stable/reference/reference.html, as in 03 F20). Assertion rewriting appends "assert ..." lines after the message, but the message still starts the string, so `^` is the right anchor for step 4.

## Files to create/change
1. tests/test_conjuncts.py
   - B1 dict: add `"ix-outputs": ("## Test output (x)\n" + _table(LESS) + "## Test outputs (notes)\n" + _table(P1_KEYS), MISS_GONE)` (03 step 1).
   - B1 dict: add `"x-key-first": (O5 + f"| {GONE} | KILLED |\n" + _table(LESS), ALL_COVERED)` (03 step 3).
   - New `A3_SRC = "def h(a, b):\n    if (\n        a\n        > b\n    ):\n        pass\n"` and `test_a3_window_on_multiline_compare`, parametrised with ids `3-3` and `4-4`:
     - 3-3 gives `(0, ["h/cmp@+2.1:ge a > b", "h/cmp@+2.1:le a > b", *ZEROS, "CONJUNCTS 2"])`.
     - 4-4 gives `(2, ["ERROR empty window: lines 4-4 in h"])`.
     - Comment on the def: `# kills x4 (A1 133)`. Comments on the B1 rows: `# kills x1` and `# kills x2`.
2. tests/test_agent_tools.py
   - New helper `_refuse_re(n)` that returns `rf"^{n} module docstring paragraphs start with 'Item 9:', not 1 \(item 134\)"`. `test_doc_paragraph_pick_refuses` uses it in place of its inline pattern.
   - DOC_PICK_REFUSED: add `"three": ("Item 9: a\n\nItem 9: b\n\nItem 9: c", 3)`.
   - New `test_doc_paragraph_refuse_anchor`:
     - Build `doc = "\n\n".join(["Item 9: p"] * 10)`.
     - Run `with pytest.raises(AssertionError, match=_refuse_re(10)) as ei: _doc_paragraph(doc, "Item 9:")`.
     - Then `assert re.search(_refuse_re(0), str(ei.value)) is None`.
     - Add `import re` if the module lacks it.
   - Docstrings:
     - `_doc_paragraph`: "(pinned for 0 and 2)" becomes "(pinned for 0, 2 and 3)".
     - Refuses test: "0 or 2 paragraphs" becomes "0, 2 or 3 paragraphs".
     - New test: "Item 144: the count pattern is anchored; 10 paragraphs never match the pattern for 0 (kills m3')".
3. scripts/check_pipeline.py, `added_report` docstring only (no code). The new clause goes in before "a path matching no file in HEAD". The new tail of the docstring, from the line that starts "read, fetch_coverage", is:
   ```
       read, fetch_coverage not "full", a shallow clone, a path git ls-tree fails on (an empty path or one outside
       the repo), a path matching no file in HEAD (a typo would give a silent 0). Then one line per open remote
       ref (raw `--no-merged HEAD` list, never open_branches(), which drops origin/main when HEAD is behind), with
       its hits; exit 1 if any ref is not computed, else 0."""
   ```
   The A127 phrase is in the earlier lines and stays whole. No test pins the rewrapped words. A Grep of tests/, scripts/, .claude/ and templates/ for "never open_branches", "a typo would give" and "fetch_coverage not" finds only this docstring and an unrelated test docstring at L7422.
4. tests/test_pipeline_check.py, in `test_added_docstrings` and one new constant next to A127:
   - `ADDED_GUARD_CLAUSES = ("a diff env variable set", "a pathspec env variable in _PATHSPEC_ENV set", "a path that starts with `:`", "the branch read", 'fetch_coverage not "full"', "a shallow clone", "a path git ls-tree fails on", "a path matching no file in HEAD")`. That is 8 phrases, one per `not computed` ADDED print, in the order of the code.
   - At the start of the test: `assert cp.added_report.__doc__ is not None, "docstring missing (run without -OO)"`.
   - `doc = " ".join(cp.added_report.__doc__.split())`. Assert every phrase is `in doc`, and the failure message names the missing phrase. Assert `len(ADDED_GUARD_CLAUSES) == len(guards)`.
   - The walk takes every `print` Call. The `and node.args` skip is removed (C2). Each call is classified by a local `_shape(call)`:
     - `literal`: args[0] is a str Constant, or a JoinedStr whose `values[0]` is a str Constant.
     - `usage`: args[0] is the Name `ADDED_USAGE`, there is exactly 1 positional arg, and the keywords are exactly `[("file", "sys.stderr")]` (by `ast.unparse` of the value).
     - `ref-first`: a JoinedStr whose `values[0]` is a FormattedValue of the Name `ref`.
     - `unknown`: anything else, which includes no args, a Starred arg, a BinOp, another Name, an empty JoinedStr and another field first.
   - Asserts:
     - `unknown == []`, failing with `print at L<n>: unknown first-argument shape` for each line.
     - `shapes.count("usage") == 1` and `shapes.count("ref-first") == 2`.
     - The existing text join is kept only for `literal` prints (unchanged results: 9 added, 8 guards).
   - The test docstring adds: "every print is literal-first, `print(ADDED_USAGE, file=sys.stderr)` (1) or `{ref}`-first (2); any other first argument fails with its line (item 144). Not read: a print through an alias, or sys.stdout.write (135 R-3)".

Not changed: ccbot/, config/, templates/, .claude/, scripts/conjuncts.py (its rules b and h already say what the new fixtures pin).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).

Steps for I2:
1. Parent = the branch head after 143's build, without 144's edits. Check that each anchor below occurs exactly once at the build.
2. Mutant rows. Run scripts/mutants.py, per file, at the build commit, with BASE exit 0, the same ids in every row, and the item-107 env line pasted (RI-015, RI-016). Selections:
   - tests/test_conjuncts.py (whole file) for x1, x4, x2.
   - tests/test_agent_tools.py (whole file) for m3', K5a, K5b.
   - tests/test_pipeline_check.py `-k "test_added_"` for A-name, A-fieldfirst, K6c, K7a.
3. Mutant rows (id: file, anchor -> replacement; expected at build; expected at parent):
   - x1: scripts/conjuncts.py `f"(?:{h})" for h in cp.RUN_HEADING.values()` -> `f"(?:{h[:-2]})" for h in cp.RUN_HEADING.values()`. Build: KILLED by `test_b1_round_scope[ix-outputs]`. Parent: SURVIVED.
   - x4: scripts/conjuncts.py `window[0] <= node.lineno <= window[1]` -> `window[0] <= node.end_lineno <= window[1]`. Build: KILLED by `test_a3_window_on_multiline_compare[3-3]` and `[4-4]`. Parent: SURVIVED.
   - x2: scripts/conjuncts.py `if i > starts[-1] and inside]` -> `if i > starts[-1] + 1 and inside]`. Build: KILLED by `test_b1_round_scope[x-key-first]`. Parent: SURVIVED.
   - m3': tests/test_agent_tools.py, inside `_refuse_re`, `rf"^{n} module` -> `rf"{n} module`. Build: KILLED by `test_doc_paragraph_refuse_anchor` only. Parent: the helper does not exist; the A1 134 m3 row (SURVIVED) stands for it.
   - K5a: tests/test_agent_tools.py `assert len(paras) == 1, f"` -> `assert len(paras) % 2 == 1, f"`. Build: KILLED by `test_doc_paragraph_pick_refuses[three]`. Parent: SURVIVED (I2 measures).
   - K5b: tests/test_agent_tools.py `if p.startswith(prefix)]` -> `if p.startswith(prefix)][:2]`. Build: KILLED by `[three]` (and by `test_doc_paragraph_refuse_anchor`, whose message then says 2). Parent: SURVIVED (I2 measures).
   - A-name: scripts/check_pipeline.py, insert before the anchor `    for p in paths:\n        held, why = _git_ok("ls-tree"` the block `    if os.environ.get("CC_144_PROBE"):\n        msg = "ADDED: not computed (probe) (item 117)"\n        print(msg)\n        return 1\n`. Build: KILLED by `test_added_docstrings`. Parent: SURVIVED.
   - A-fieldfirst: the same insert with `print(f"{'ADDED'}: not computed (probe) (item 117)")` and no `msg` line. Build: KILLED by `test_added_docstrings`. Parent: SURVIVED.
   - K6c: scripts/check_pipeline.py, insert after the anchor line `        print(f"{ref}: k = {res['k']} (bases {', '.join(b[:7] for b in res['bases'])}{more})"` the lines `        if os.environ.get("CC_144_PROBE"):\n            print(f"{ref}: probe")`. Build: KILLED by `test_added_docstrings` (ref-first count 3). Parent: SURVIVED (I2 measures).
   - K7a: scripts/check_pipeline.py docstring `a path git ls-tree fails on (an empty path` -> `a path (an empty path`. Build: KILLED by `test_added_docstrings`. Parent: the clause does not exist (the absent clause is what 144 fixes).
4. Show the AST shapes. Paste `ast.dump` of args[0] for the prints at the anchors `print(ADDED_USAGE`, the glob-path print, `{ref}: not computed`, `{ref}: k =` and `  {ref}:{path}` under python3.11 and python3. Write "3.10 not checked (not installed, RI-008)".
5. Compile with `python3.11 -m py_compile` on the 4 changed files (RI-008).
6. Run the full suite. It fails only on the known red `test_repo_pipeline_has_no_skipped_items`, plus any red line that is identical at the parent after 143. I2 reports pytest's own counts. New ids expected: 4 in test_conjuncts (ix-outputs, x-key-first, a3 3-3, a3 4-4), 2 in test_agent_tools (refuse_anchor, [three]), 0 in test_pipeline_check. Any difference is a deviation.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 0: plan on the head after 143; rows defined there; parent survival | Fit check C5; Tests and checks steps 1-3 (anchors by text, parent column per row) |
| Step 1: T1 `ix-outputs` gives MISS_GONE; kills x1 | Files 1 (B1 `ix-outputs`); row x1 |
| Step 1 Feasibility: real-file count 0 | Extra research 2 (Grep re-run 2026-12-09: 0) |
| Decision 1 optional second T1 id (A1 direction) | DROPPED: one killing id meets "each named survivor is killed by a new test"; keeps 144 in scope (C4) |
| Step 2: T2 A3_SRC windows 3-3 / 4-4; kills x4 | Files 1 (`test_a3_window_on_multiline_compare`); row x4 |
| Step 3: T3 `x-key-first` gives ALL_COVERED; kills x2 | Files 1 (B1 `x-key-first`); row x2 |
| Step 4: `_refuse_re` helper plus negative check over 10 paragraphs; kills m3' | Files 2; row m3' |
| Step 5: DOC_PICK_REFUSED `three`; docstrings 0, 2 and 3; kills K5a, K5b | Files 2; rows K5a, K5b |
| Step 6: exact-shape assert (literal-first, ADDED_USAGE x1, `{ref}`-first x2, unknown fails with line); kills A-name, A-fieldfirst, K6c; AST dump on 3.11/3.13 | Files 4 (`_shape`, asserts, C2 no-args); rows A-name, A-fieldfirst, K6c (C1 env-guarded); Tests and checks step 4 |
| Step 7: ls-tree docstring clause; ADDED_GUARD_CLAUSES (8); count tied to guards; kills K7a | Files 3 (exact words, C3); Files 4 (constant, asserts); row K7a |
| Step 8: whole-run checks (suite, py_compile, mutants BASE/env, new-id count) | Tests and checks steps 2, 5, 6 |
| Missing inputs: `added_report` def not found or 2+ | existing `assert len(func) == 1`, kept |
| Missing inputs: unreadable print first argument | Files 4 `unknown` shape, fails with `print at L<n>` (rows A-name, A-fieldfirst) |
| Missing inputs: `__doc__` None under -OO | Files 4 explicit assert with "docstring missing (run without -OO)" |
| Missing inputs: python3.10 absent | Tests and checks step 4 "not checked (not installed, RI-008)" |
| Missing inputs: window with 0 keys | step 2 id `4-4` (ERROR empty window, exit 2) |
| Missing inputs: md with no opener | existing B1 `vi`, unchanged |
| Missing inputs: AssertionError under `python -O` | pytest.raises fails with DID NOT RAISE; no new test (pytest is not run under -O here) |
| Self-check rows (step 1-7 arithmetic, docstring clauses) | carried as the expected outputs in Files 1-4 and Expected result |
| Person-followed rule (001 slack/tolerance/cap) changed by code | none changed; no rule text update or request needed |

## Guardrail tests
- Feasibility: rule h section close (`\b`) → `test_b1_round_scope[ix-outputs]` (fixture: 1 opener of 2 `## ` headings; real files with a word char after a run heading: 0, Grep 2026-12-09). Rule b window on a multi-line node → `test_a3_window_on_multiline_compare[3-3]` (2 keys) and `[4-4]` (0 keys, ERROR). Rule h first row after the opener → `[x-key-first]` (45 of 45). The `_doc_paragraph` count rule → `[none]`, `[inside]`, `[two]`, `[three]`, `refuse_anchor` (counts 0, 0, 2, 3, 10 refused; `pick_one` 1 accepted). Print selector → `test_added_docstrings` (13 of 13 prints classified: 10 literal, 1 usage, 2 ref-first, 0 unknown, at L2338-2405 on 2026-12-09). Clause table → 8 clauses = 8 guards.
- Missing inputs: unreadable print shape → `test_added_docstrings` fails by line (A-name, A-fieldfirst rows). Empty window → `[4-4]`. Docstring None → explicit assert message (not run under -OO; message only).
- Compound checks: none. No production function's logic changes (scripts/check_pipeline.py gets only a docstring, and scripts/conjuncts.py is unchanged). The new conditions are in test code (`_shape` in `test_added_docstrings`), and the rows A-name, A-fieldfirst and K6c pin them. So no conjuncts.py target is named.
- Info rows: none. Each prediction is an exact pinned output.
- Guard flags: none (no flag tuple added or changed).
- Mutant ids: x1, x4, x2, m3', K5a, K5b, A-name, A-fieldfirst, K6c, K7a.

## Expected result
- On the build, every new id passes: `test_b1_round_scope[ix-outputs]` = MISS_GONE, `[x-key-first]` = ALL_COVERED, `test_a3_window_on_multiline_compare[3-3]` and `[4-4]` as above, `test_doc_paragraph_pick_refuses[three]`, `test_doc_paragraph_refuse_anchor`. `test_added_docstrings` passes, with 13 prints classified (0 unknown) and 8 clauses for 8 guards.
- Every mutant row is KILLED at the build by the named test. x1, x4, x2, K5a, K5b, A-name, A-fieldfirst and K6c are SURVIVED at the parent. m3' and K7a have no parent code.
- Full suite: only the known red `test_repo_pipeline_has_no_skipped_items` (and any 143 red that is identical at the parent). 6 new ids. py_compile on 3.11 is clean.
- `added_report` behaviour is unchanged. Only its docstring gains the ls-tree clause.

## Recurring issues checked
- RI-001 (ESCALATED): every window or count rule has a dated, re-runnable count (Guardrail tests, Feasibility; Grep 2026-12-09 gives 0 real files). Nothing is claimed as "always".
- RI-014 (OPEN): not touched. No git walk or clone-depth logic changes.
- RI-017 (OPEN): this file has no HTML comment, and its backticks are in balanced pairs.
- RI-002 (GUARDED): unknown print shapes, no-arg prints and a None docstring fail. Nothing is defaulted or skipped (C2).
- RI-012 (GUARDED): steps 4 and 6 add negative text checks (the anchored pattern, the exact shape list).
- RI-006: mutant ids are listed with no typed total. New-id counts come from pytest.
- RI-008: py_compile on 3.11. 3.10 is named as not checked.
- RI-009: the build order after 143 and the text anchors are stated (C5).
- RI-015 / RI-016: the env line, BASE exit 0 and same-ids rules are in Tests and checks step 2.
- RI-003, RI-004, RI-005, RI-007, RI-010, RI-011, RI-013, RI-018: checked. Not affected (no calendar, worked example, threshold, scope skip, log batch, branch diff, realtest report or probe baseline change).

Log fields: FIT WITH CHANGES | 4 files planned
