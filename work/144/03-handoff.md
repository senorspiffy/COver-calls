# 03 Research hand-off - 144
Status: READY

Scope: FULL (request.md L3), so R3 writes no 07-audit-task.md. This item changes tests (tests/test_conjuncts.py, tests/test_agent_tools.py, tests/test_pipeline_check.py) and one docstring in scripts/check_pipeline.py; I1-I3 build and check them. The item is EFFICIENCY, not BUG, so step 3 (prevention guardrail) does not apply. Each pin below still names the mutant it must kill.

Build order: 144 is built after 143 (orchestrator note). work/143/02-improvements.md L17, L30 and L66 plan edits to tests/test_pipeline_check.py, so steps 6-7 share a file with 143. run-item.md L17 says such items are "built (I2-I3) one after another, never in parallel". I1 plans on the branch head after 143's build and re-reads `test_added_docstrings` there before planning steps 6-7.

Recurring issues checked (logs/recurring-issues.md, read first): RI-001 (ESCALATED), RI-014 (OPEN), RI-017 (OPEN), plus RI-002, RI-003, RI-004, RI-005, RI-006, RI-007, RI-008, RI-009, RI-010, RI-011, RI-012, RI-013, RI-015, RI-016 and RI-018. Results are at the end of this file.

## Fact check
| Claim | Source | Result (VERIFIED/WRONG/UNSUPPORTED) | Fix |
|---|---|---|---|
| 01 F1: RI-002 is GUARDED, with the 133/134 survivors listed as near misses routed to 144; RI-012 is GUARDED; 135 closed the 117 diff-env note | logs/recurring-issues.md:33, :151 | VERIFIED | - |
| 01 F2: the known red test is tests/test_pipeline_check.py::test_repo_pipeline_has_no_skipped_items | logs/audit/2026-12-09-141.md:87; logs/recurring-issues.md:196-200 | VERIFIED | - |
| 01 F3: 133, 134 and 135 all have A1 PASS with Findings None; every target is a follow-up | logs/audit/2026-12-01-133.md:141-154; -134.md:208-216; -135.md:151-161 | VERIFIED | - |
| 01 note: "(x4)" and "(x2)" in the request are A1 mutant ids, not counts | logs/audit/2026-12-01-133.md:85, :87 | VERIFIED | - |
| 01 F4: the `_last_run_rows` opener joins the `(?:h)` groups; a row is kept when `i > starts[-1] and inside` | scripts/conjuncts.py:429-436 | VERIFIED | - |
| 01 F5: RUN_HEADING = `## Test output\b` / `## Tests re-run\b` | scripts/check_pipeline.py:599 | VERIFIED | - |
| 01 F6: in `_section_flags`, an opener row opens a section (the row itself is False) and an "out" row matching `#{1,2} ` closes it (also False) | scripts/check_pipeline.py:1902-1916 | VERIFIED | - |
| 01 F7: `\b` doc quote ("... but not 'attempt' or 'atlas'") | https://docs.python.org/3/library/re.html (fetched 2026-12-09) | VERIFIED | - |
| 01 F7: with `\b`, `## Test outputs (notes)` closes a section; without `\b` it opens one | code trace: x1 cuts `\b` in conjuncts.py L431 (`h[:-2]`, logs/audit/2026-12-01-133.md:84), and the same opener is passed to `_section_flags` (L435) | VERIFIED | - |
| 01 F8: I3's l13 SURVIVED (0 of 88) and so did A1's x1; neither is equivalent; no real step file has such a heading | work/133/06-verification.md:659, :3135; logs/audit/2026-12-01-133.md:101, :130-132; R3 Grep (see Feasibility) | VERIFIED | - |
| 01 F9: A1's "expect MISSING, exit 1" is what the mutant gives; on A1's fixture the build gives ALL_COVERED | trace of rule h (conjuncts.py:53-57) and F4-F6 | VERIFIED | - |
| 01 F10: the B1 harness (GONE, LESS, MISS_GONE, ALL_COVERED, test_b1_round_scope) can be reused | tests/test_conjuncts.py:602-634 | VERIFIED | - |
| 01 F11: `_in` tests only `node.lineno`; it is used for BoolOp operands, tests, keyed nodes and calls | scripts/conjuncts.py:150-151, 209-211, 268 | VERIFIED | - |
| 01 F12: rule b says "only nodes whose lineno is in [A, B]" | scripts/conjuncts.py:14-17 | VERIFIED | - |
| 01 F13: lineno and end_lineno are "the first and last line numbers of source text span" | https://docs.python.org/3/library/ast.html (fetched 2026-12-09) | VERIFIED | - |
| 01 F14: in A1_SRC every keyed or test node sits on one line, so x4 cannot change any result | tests/test_conjuncts.py:581-590; logs/audit/2026-12-01-133.md:87, :112 | VERIFIED | - |
| 01 F15: for a two-line Compare, window 3-3 lists the cmp keys (x4 gives ERROR empty window) and window 4-4 gives ERROR empty window (x4 lists the keys) | trace of conjuncts.py:203-233 and rule b; exact lines in Implementation map step 2 | VERIFIED | - |
| 01 F15: the key text follows `nt/cmp@+3.1:ge a > 1` / `:le`, with the segment collapsed to one space | tests/test_conjuncts.py:357-359; scripts/conjuncts.py:49-50, 425 | VERIFIED | - |
| 01 F16: every B1 fixture puts the `_table` header right after the opener | tests/test_conjuncts.py:178-180, 616-626 | VERIFIED | - |
| 01 F17: x2 fails closed; a fixture with a key row first gives ALL_COVERED on the build and MISS_GONE under x2 | logs/audit/2026-12-01-133.md:142, :153-154; trace of L436 | VERIFIED | - |
| 01 F18: I3's l10 (`>` -> `>=`) is equivalent | logs/audit/2026-12-01-133.md:127-129 | VERIFIED | - |
| 01 F19: the refuses test uses `match=rf"^{n} module docstring paragraphs ..."` | tests/test_agent_tools.py:920-925 | VERIFIED | - |
| 01 F20: pytest checks `match` with re.search on the exception text; `^` matches the start of the string | https://docs.pytest.org/en/stable/reference/reference.html; https://docs.python.org/3/library/re.html (both fetched 2026-12-09) | VERIFIED | - |
| 01 F21: A1's m3 (drop the `^`) SURVIVED, 0 of 230 | logs/audit/2026-12-01-134.md:163, :181, :199-201 | VERIFIED | - |
| 01 F22: no positive match case can fail under m3, so a negative check through one shared pattern is needed; A1 accepts that, or dropping the claim | logs/audit/2026-12-01-134.md:212-214; trace | VERIFIED | - |
| 01 F23: `_doc_paragraph` asserts `len(paras) == 1`; DOC_PICK_REFUSED has none (0), two (2) and inside (0) | tests/test_agent_tools.py:885-889, 913-917 | VERIFIED | - |
| 01 F24: 134 says the rule is pinned for 0 and 2 matches only; A1 suggests a `three` fixture | work/134/05-build-report.md:761; work/134/06-verification.md:40; logs/audit/2026-12-01-134.md:215 | VERIFIED | - |
| 01 F25: the candidate mutant `len(paras) % 2 == 1` still refuses 0 and 2 but returns a paragraph for 3 | trace: 0%2=0, 2%2=0, 3%2=1 | VERIFIED | - |
| 01 F26: the test walk keeps only `print` Calls and joins the str Constants of args[0]; JoinedStr doc quote | tests/test_pipeline_check.py:7556-7564; https://docs.python.org/3/library/ast.html | VERIFIED | - |
| 01 F27: `print(msg)` joins to ""; a field-first f-string joins to text starting ":"; A-name and A-fieldfirst SURVIVED, 0 of 80 | logs/audit/2026-12-01-135.md:73-74, 94-96 | VERIFIED | - |
| 01 F28: `added_report` has 13 prints; 3 of them do not start with a literal (L2354, L2397, L2402); L2404 starts with the Constant "  " | scripts/check_pipeline.py:2338-2405 (R3 recount) | VERIFIED | - |
| 01 F29: L2397 `{ref}: not computed ({why})` is not selected by the `items`/`added` asserts | tests/test_pipeline_check.py:7564-7571 | VERIFIED | - |
| 01 F30: JoinedStr shapes on 3.10-3.13 (a leading empty Constant, how implicit concatenation splits) | none (01 marks it UNVERIFIED) | UNSUPPORTED | Removed as a claim. Map step 6 has I2 print the AST shapes on 3.11 and 3.13 |
| 01 F32: the docstring names 7 guards and none for the ls-tree failure; that guard is "covered only by the tag pin" | scripts/check_pipeline.py:2339-2346, 2381-2385; tests/test_pipeline_check.py:7880-7896 | WRONG | The docstring clause is missing (true), but "only" is wrong. `test_added_empty_or_outside_path_not_computed[empty, outside]` also pins the guard's behaviour: it asserts `ADDED: not computed (git ls-tree failed (exit ` ... `(item 117)`. Only the docstring clause is unpinned. |
| 01 F31: R-2 (t-string) and R-3 (stdout.write/logging) are not in this request | work/135/03-handoff.md:87; work/144/request.md:9 | VERIFIED | - |
| 01 F33: docstring pin A127 checks one phrase | tests/test_pipeline_check.py:7211, 7550 | VERIFIED | - |
| 01 F34: check_pipeline.py is in RULE_PATHS, so a branch that changes it is a RULES BRANCH | scripts/check_pipeline.py:631; .claude/commands/run-item.md:12 | VERIFIED | - |
| 01 F35: overlap with 143 in tests/test_pipeline_check.py (left UNVERIFIED in 01) | work/143/request.md:15; work/143/02-improvements.md:17, 30, 66 | UNSUPPORTED | Fixed with a new source: 143's 02 plans edits to tests/test_pipeline_check.py, so the overlap is planned, not just possible. Build 144 after 143 |
| 01 F36: re.match is soft deprecated in favour of prefixmatch() in 3.15; keep `.match` for 3.10+ | https://docs.python.org/3/library/re.html; scripts/conjuncts.py:6-7 | VERIFIED | - |
| 01 Numbers: base ids are 88 (133), 230 (134) and 80 (135 selection) | logs/audit/2026-12-01-133.md:100; -134.md:76; -135.md:93 | VERIFIED | - |
| 01 Numbers: 13 prints; 9 start with `ADDED:` and 8 of those contain `not computed`; this matches `len(added) == 9` and `len(guards) == 8` | scripts/check_pipeline.py:2354-2404; tests/test_pipeline_check.py:7569-7570; logs/audit/2026-12-01-135.md:36 | VERIFIED | - |
| 01 Numbers: 8 guard prints vs 7 docstring clauses leaves 1 unnamed (L2384) | scripts/check_pipeline.py:2339-2346, 2359-2387 | VERIFIED | - |
| 01 Numbers: T2 loc `+2` = Compare line 3 - def line 1 (rule f) | scripts/conjuncts.py:45 | VERIFIED | - |
| 01 Fit: tooling only; no ccbot/, config/, broker or order path; no $3k rule touched | file list in map | VERIFIED | - |
| 01 OQ5: 143 needed the person's OK on its rule text | work/143/request.md:7, :20; logs/audit/2026-12-09.md:21 | VERIFIED | - |
| 02: 144 was opened 2026-11-30/12-01 as "test pins for 133/134/135 survivors" | logs/audit/2026-11-30.md:127; logs/efficiency/2026-11-30.md:6 | VERIFIED | - |
| 02: 144 was STUCK from 12-01 to 12-08 and runs on 12-09 | STUCK lines in logs/audit/2026-12-01.md to -12-04.md, -12-08.md and -12-09.md:21; logs/efficiency/2026-12-09.md:7 | VERIFIED | - |
| 02: RI-012's root cause; I3 sent 084 and 082 back for missing negative text-match tests | logs/recurring-issues.md:151-152 | VERIFIED | - |
| 02: A1 133's x1, x2 and x4 SURVIVED (0 of 88); x2 is low priority | logs/audit/2026-12-01-133.md:84-87, 101-112, 153-154 | VERIFIED | - |
| 02: A1 134 follow-up 3: presence-only pins pass when a closing sentence is added back | logs/audit/2026-12-01-134.md:216-217 | VERIFIED | - |
| 02: A1 135 point 2 accepted the hard-coded 9/8 counts | logs/audit/2026-12-01-135.md:136-137 | VERIFIED | - |
| 02: no earlier attempt at these pins exists (work/144 had only request.md before 01) | Glob work/144/* (request, 01, 02 only) | VERIFIED | - |
| 02 FOR 1: with the inverted T1 fixture, the build gives MISS_GONE (exit 1) and x1 gives ALL_COVERED (exit 0), the fail-open direction | trace of conjuncts.py:429-436 and check_pipeline.py:1902-1916; logs/recurring-issues.md:34; logs/audit/2026-12-01-133.md:130-131 | VERIFIED | - |
| 02 FOR 2: one pattern helper plus a negative check (n=0 against the message for 10 paragraphs) kills m3; m3 must be re-defined on the helper | trace (F20, F22); logs/audit/2026-12-01-134.md:212-214 | VERIFIED | - |
| 02 FOR 3: an exact, counted allow-list (ADDED_USAGE on stderr, two `{ref}`-first f-strings) that fails closed on any other shape | scripts/check_pipeline.py:2354, 2397, 2402; logs/audit/2026-12-01-135.md:154-157 | VERIFIED | - |
| 02 AGAINST 1: items that change the same file are built one after another | .claude/commands/run-item.md:17 | VERIFIED | - |
| 02 AGAINST 2/3: T3 fails closed, T5 has no measured mutant, T7 is presence-only; the T2-T5 outputs are derived, not run | logs/audit/2026-12-01-133.md:153-154; -134.md:215-217; 01 F15/F17/F22/F25 | VERIFIED | - |
| 02 holes T3: whether `_md_lines` reads a key row right after a heading as "out" (left UNVERIFIED) | scripts/check_pipeline.py:866-902 (a line with no fence and no comment opener goes through `_md_inline` and is appended as `out`) | UNSUPPORTED | Fixed with a new source: checked in code, so no longer open |
| 02 holes T5: the `_doc_paragraph` docstring says "(pinned for 0 and 2)" and the refuses test docstring says "0 or 2" | tests/test_agent_tools.py:886, :922 | VERIFIED | - |
| 02 holes T7: whether a docstring edit to check_pipeline.py needs the person's OK under run-item (left UNVERIFIED) | Grep of .claude/ for `RULE_PATHS`, `person's OK`, `rule text` (only i1 L13 and a1's RULES BRANCH text match); run-item.md L12 | UNSUPPORTED | Fixed with a new source: no written rule asks for the person's OK on a docstring that describes code. RULE_PATHS only drives the RULES BRANCH line, and this branch is already a rules branch because of 143 (.claude/, templates/). The person sees the edit in PR review. |
| 02 Languages: N/A; no non-English and no new external sources | 01/02 source lists | VERIFIED | - |

**Totals:** 61 rows checked → **56 VERIFIED as-is**, **4 fixed**, **1 removed**
(fixed = claim kept with a correction or new source; removed = claim dropped with nothing in its place)

## Removed claims
- 01 F30 (JoinedStr shapes across CPython 3.10-3.13). It had no source and was a question, not a fact. In its place map step 6 adds a check, not a claim: I2 prints the AST shapes on 3.11 and 3.13, and 3.10 is "not checked (not installed, RI-008)".

## Decisions on 01's open questions
1. T1: use the inverted fixture (02 FOR 1). The build gives MISS_GONE (exit 1); x1 gives ALL_COVERED (exit 0). A1's original direction can be added as an optional second id: there the build gives ALL_COVERED, and x1 gives 45 MISSING plus 1 UNKNOWN for the stale row. Do not copy "expect MISSING" as the build's result.
2. T4: option (a), a shared helper plus a negative check (02 FOR 2).
3. T5: two kill targets. K5a: `len(paras) == 1` -> `len(paras) % 2 == 1`. K5b: `paras = [...]` -> `paras = [...][:2]` (a cap); with 3 matches the message then says "2", so `^3` fails. Both mutants still refuse 0 and 2, so by trace both survive at the parent. I2 measures this.
4. T6: an exact allow-list with counts (02 FOR 3), checked against the 3.11 and 3.13 ASTs (step 6).
5. T7: keep it in 144. The request asks for it, and no person's OK is needed (fact-check row "02 holes T7"). Pin it with a clause table tied to the guard count, not a bare `in`.
6. Overlap with 143: build 144 after 143 (see the header).

## Implementation map
| Step | Change | Inputs | Outputs | How we check it | Feasibility |
|---|---|---|---|---|---|
| 0 | I1 bases the plan on the branch head after 143's build and defines every mutant row on that head, each anchor counted once. A row on code that already exists at the parent must SURVIVE there (the parent is the head without 144's edits) | branch daily-fixes/2026-12-09 after 143 | 04 with rows x1, x4, x2, m3', K5a, K5b, A-name, A-fieldfirst, K6c, K7a | mutants.py BASE exit 0. A1 already measured x1, x2, x4, m3 (old anchor), A-name and A-fieldfirst as SURVIVED. I2 measures K5a, K5b and K6c at the parent. m3' and K7a mutate code that exists only in the build, so their parent check is the A1 m3 row and the absent clause | - |
| 1 | T1: in tests/test_conjuncts.py, B1 gets the id `ix-outputs`, built as `"## Test output (x)\n" + _table(LESS) + "## Test outputs (notes)\n" + _table(P1_KEYS)`, expecting MISS_GONE | B1 harness (L602-634) | 1 new id | On the build `test_b1_round_scope[ix-outputs]` passes with `(1, [*P1, "MISSING fx/cmp@+1.2:gt", "CHECK 44 of 45 listed covered, 1 missing, 0 unknown"])`. x1 (conjuncts.py L431 `f"(?:{h})"` -> `f"(?:{h[:-2]})"`) is KILLED by this id | Section window (rule h), fixture: 2 headings; the build opens on 1 (`## Test output (x)`), x1 on both. Rows read: 46 of 95 (build), 47 of 95 (x1). Real step files where `\b` decides: none. A Grep over work/ for `^## ` + a run heading + a word character on 2026-12-09 found 0 matches, so the change alters no real result |
| 2 | T2: new test `test_a3_window_on_multiline_compare` with `A3_SRC = "def h(a, b):\n    if (\n        a\n        > b\n    ):\n        pass\n"` and params `3-3` and `4-4` | conjuncts.main via `_run` | 2 new ids | 3-3 gives `(0, ["h/cmp@+2.1:ge a > b", "h/cmp@+2.1:le a > b", *ZEROS, "CONJUNCTS 2"])`. 4-4 gives `(2, ["ERROR empty window: lines 4-4 in h"])`. x4 (`_in`: `node.lineno` -> `node.end_lineno`) is KILLED by both ids | `--lines` window (rule b): 3-3 gives 2 keys of 2. 4-4 gives 0 keys, which is the stated empty result `ERROR empty window` (exit 2, named reason). x4 swaps the two |
| 3 | T3: B1 gets the id `x-key-first`: `O5`, then one key row for GONE (the same row form `_table` writes, outcome KILLED), then `_table(LESS)`. It expects ALL_COVERED | B1 harness | 1 new id | The build passes with `(0, [*P1, "CHECK 45 of 45 listed covered, 0 missing, 0 unknown"])`. x2 (`i > starts[-1]` -> `i > starts[-1] + 1`) is KILLED by this id (its result is MISS_GONE) | Row window after the opener: the build reads 47 of 48 rows (all but the opener) and covers 45 keys; x2 reads 46 rows and covers 44 keys |
| 4 | T4: tests/test_agent_tools.py gets the helper `_refuse_re(n)`, which returns the L924 pattern (with `^`), and `test_doc_paragraph_pick_refuses` uses it. The new `test_doc_paragraph_refuse_anchor` builds 10 paragraphs `Item 9: p` joined by `\n\n`, runs `pytest.raises(AssertionError, match=_refuse_re(10))`, then `assert re.search(_refuse_re(0), str(ei.value)) is None` | `_doc_paragraph` (L885-889) | 1 helper, 1 new id | On the build all refuses ids and the new id pass. m3' (`^` dropped inside `_refuse_re`) is KILLED by the new id only, because `0 module` is found at index 1 of `10 module` | - |
| 5 | T5: DOC_PICK_REFUSED gets `"three": ("Item 9: a\n\nItem 9: b\n\nItem 9: c", 3)`. The `_doc_paragraph` docstring changes "(pinned for 0 and 2)" to "(pinned for 0, 2 and 3)", and the refuses test docstring changes "0 or 2" to "0, 2 or 3" | DOC_PICK_REFUSED (L913-917) | 1 new id | On the build `test_doc_paragraph_pick_refuses[three]` passes. `[three]` kills K5a (no raise for 3) and K5b (message "2 ...", so `^3` fails); both SURVIVE at the parent | Count rule `len(paras) == 1`: the fixtures refuse counts 0, 0, 2 and 3 (and 10 in step 4) and accept 1 |
| 6 | T6: `test_added_docstrings` gets an exact-shape assert over every `print` Call in `added_report`. args[0] must be a str Constant or a JoinedStr whose values[0] is a str Constant. Otherwise it must be one of two known shapes: the Name `ADDED_USAGE` with `file=sys.stderr` (count 1), or a JoinedStr whose values[0] is a FormattedValue of the Name `ref` (count 2). Any other shape (a Name, a Starred arg, no args, a different field first) fails with its line number and is never skipped. The test's docstring is updated to say this | ast of scripts/check_pipeline.py | 0 new ids (assert added to an existing id) | The build passes with 10 literal-first + 1 + 2 = 13 prints. `test_added_docstrings` kills A-name and A-fieldfirst (A1 135 rows, re-anchored at the current lines) and K6c (a new `print(f"{ref}: x")` after L2402). I2 pastes `ast.dump` of args[0] for L2354, L2367, L2397, L2402 and L2404 under python3.11 and python3 (3.13); 3.10 is "not checked (not installed, RI-008)" | Print selector on 2026-12-09 (L2338-2405): 13 of 13 prints read, 0 skipped, 0 unknown |
| 7 | T7: the `added_report` docstring in scripts/check_pipeline.py gets a guard clause for the ls-tree failure, placed before "a path matching no file in HEAD". I1 picks the exact words; A127's phrase must stay whole. tests/test_pipeline_check.py gets `ADDED_GUARD_CLAUSES` (8 phrases, one per `not computed` ADDED print). `test_added_docstrings` asserts each phrase is `in` the whitespace-normalised docstring and that `len(ADDED_GUARD_CLAUSES) == len(guards)` | check_pipeline.py L2339-2346 | docstring +1 clause; 1 constant; 2 asserts | The build passes. K7a (the new clause removed from the docstring) is KILLED. A 9th `not computed` ADDED print with no clause fails both `len(guards) == 8` and the clause-count assert. The behaviour fixture `test_added_empty_or_outside_path_not_computed[empty, outside]` still passes | Clause table: 8 clauses for 8 guard prints (7 today + 1) |
| 8 | Whole-run checks | all of the above | 05/06 | The full suite fails only the known red `test_repo_pipeline_has_no_skipped_items`, plus any 143 line that is identical at the parent. `python3.11 -m py_compile` on the 4 files (RI-008). mutants.py with BASE exit 0, the same ids in every row, and run-item's item-107 env line pasted (RI-015, RI-016). New ids expected from this map: 4 in test_conjuncts (steps 1, 2 x2, 3), 2 in test_agent_tools (steps 4, 5), 0 in test_pipeline_check; I2 reports pytest's own count, and any difference is a deviation | - |

## Missing inputs
| Input (where it enters) | When absent | Reason code / report text |
|---|---|---|
| the `added_report` FunctionDef in check_pipeline.py (steps 6, 7) | not found, or 2+ defs | the existing `assert len(func) == 1` fails; never an empty walk that passes |
| a `print` first argument the walk cannot read: a Name other than ADDED_USAGE, a Starred arg, no positional arg, a field other than `{ref}` first (step 6) | present but unreadable | the test fails naming the line (`print at L<n>: unknown first-argument shape`); never skipped, never counted as a literal |
| `added_report.__doc__` (step 7) | None (run under -OO) | the assert fails with "docstring missing (run without -OO)" (the wording test_agent_tools uses); never a pass |
| python3.10 for the AST shape check (step 6) | not installed | "not checked (not installed, RI-008)" in 05/06; no claim about 3.10 |
| a `--lines` window with no key (step 2) | 0 keys in the window | `ERROR empty window: lines A-B in <fn>`, exit 2 (rule b) |
| an md with no run heading (steps 1, 3) | no opener | read whole (rule h, existing; B1 `vi`); not changed here |
| the AssertionError text under `python -O` (steps 4, 5) | `assert` stripped, so nothing raises | `pytest.raises` fails loudly ("DID NOT RAISE"); never a pass |
| no ticker screen in this item | - | ccbot/screen.TESTS and ccbot/missing.MISSING_POLICY do not apply (no ticker, no PASS claimed) |

## Self-check
Re-derive every numeric threshold in the map from that step's "How we check it" formula, and run every worked example against the trigger of the rule it shows. Show the arithmetic.
Rule text vs fixtures: for each clause of a rule text (template line, docstring, usage line), list every fixture outcome it speaks about and mark it holds, fails or silent; a clause that fails is fixed before READY, and a clause no fixture speaks about gets one (item 121).
| Rule | Check formula | Arithmetic | Result |
|---|---|---|---|
| Step 1 CHECK line | `_check_line(n, m, u)` = `CHECK {n-m} of {n} ... {m} missing, {u} unknown` | P1 has 45 keys (`_check_line(45, ...)` in B1), so LESS has 45 - 1 = 44. With n=45, m=1, u=0: 45 - 1 = 44, giving "CHECK 44 of 45 listed covered, 1 missing, 0 unknown"; exit 1 because m + u = 1 > 0 | holds (= MISS_GONE) |
| Step 1 rows read | rows with i > starts[-1] and inside | Rows: opener (1) + LESS table (2 + 44 = 46) + notes heading (1) + full table (2 + 45 = 47) = 95 (indexes 0-94). Build: starts = [0]; the notes heading at index 47 matches `#{1,2} ` and closes the section, so rows 1-46 are read (46 rows, 44 keys). x1: starts = [0, 47], so rows 48-94 are read (47 rows, 45 keys) | holds |
| Step 1 `\b` | `re.match("## Test output\\b", "## Test outputs (notes)")` | "t" is followed by "s", both `\w`, so there is no boundary and the result is None; without `\b` it matches | holds |
| Step 2 loc and keys | loc = node lineno - def lineno; the cmp ops for `>` are ge and le (T1, as in nt L358) | 3 - 1 = 2, so `@+2.1`. 1 Compare x 2 ops = CONJUNCTS 2. The segment "a\n        > b" collapses to "a > b" | holds |
| Step 2 windows | the build tests `A <= lineno <= B`; x4 tests end_lineno | The Compare has lineno 3 and end_lineno 4. Build 3-3: 3 is in [3,3], keys. Build 4-4: 3 is not in [4,4], none. x4 3-3: 4 is not in [3,3], none. x4 4-4: 4 is in [4,4], keys. The If (lines 2-6) is a stmt whose test is keyed, so it adds no key either way | holds |
| Step 3 | x2 keeps rows with i > starts[-1] + 1 | Opener at 0, GONE row at 1, header 2, separator 3, LESS rows 4-47 (48 rows). The build keeps rows 1-47: 44 + 1 = 45 keys, CHECK 45 of 45. x2 keeps rows 2-47: 44 keys, MISSING GONE | holds |
| Step 4 | `re.search("^0 module", "10 module ...")`, with and without `^` | With `^`: position 0 is "1", so no match. Without `^`: "0 module" matches at index 1, the negative assert fails, and the mutant is killed | holds |
| Step 5 | K5a `len % 2 == 1`; K5b cap `[:2]` | K5a: 0%2=0 (refused), 2%2=0 (refused), 3%2=1 (returns, so `[three]` fails), 1%2=1 (pick_one still passes). K5b: lengths 0, 0 and 2 are unchanged; 3 becomes 2, the message reads "2 module ...", and `^3` fails | holds |
| Step 6 counts | literal-first + ADDED_USAGE + `{ref}`-first = all prints | Literal-first: L2359, 2363, 2367, 2372, 2376, 2379, 2384, 2387, 2391, 2404 = 10. Add 1 (L2354) and 2 (L2397, L2402): 13 = total prints | holds |
| Step 7 counts | clauses == guards | 9 `ADDED:` prints minus 1 (L2391 "0 open branches", no `not computed`) = 8 guards. 7 docstring clauses + 1 new = 8 | holds |
| New docstring clause (step 7) "an ls-tree read that fails" | fixture outcome | `test_added_empty_or_outside_path_not_computed[empty]` and `[outside]` assert the ls-tree `not computed` line (L7880-7896) | holds |
| `_doc_paragraph` docstring "(pinned for 0, 2 and 3)" | fixture outcomes | none = 0, inside = 0, two = 2, three = 3 (step 5), plus 10 (step 4) | holds (10 is extra; the text says "pinned for", not "only") |
| Refuses test docstring "0, 2 or 3 ... fail with the count named" | fixture outcomes | ids none, inside, two, three | holds |
| conjuncts rule h "up to the next `# `/`## ` out line" | fixture outcome | in `ix-outputs`, a `## ` heading that only starts like an opener closes the section (step 1) | holds (no fixture covered this shape before) |
| conjuncts rule b "only nodes whose lineno is in [A, B]" | fixture outcome | step 2, windows 3-3 and 4-4 on a two-line node | holds (no fixture covered multi-line nodes before) |
| test_added_docstrings docstring (updated in step 6) "every print is literal-first or one of 3 named shapes" | mutant outcomes | A-name, A-fieldfirst and K6c each fail the new assert | holds by trace; I2 confirms in steps 0 and 8 |
| Worked examples | - | none with prices: no premium, yield, breakeven or annualised figure in this item | n/a |

Recurring issues, checked against this file:
- RI-001 (ESCALATED): every window or selector rule has a computed count in Feasibility (steps 1, 2, 3, 5, 6, 7). The step 1 real-file count can be re-run with a Grep over work/. Step 2's empty window has its named reason. No "always" or "every" appears without a count.
- RI-014 (OPEN): not touched; no git-walk or clone-depth logic changes.
- RI-017 (OPEN): this file has no HTML comment (the template's two comment notes were not copied), so none can be left unclosed.
- RI-002: unknown print shapes and a missing docstring fail; nothing is defaulted.
- RI-004/RI-005: every fixture prediction is traced step by step (Self-check).
- RI-006: check_handoff confirms the totals.
- RI-007: Scope is FULL; R3 wrote no code.
- RI-008: py_compile runs on 3.11, and 3.10 is named as not checked.
- RI-009: the overlap with 143 and the build order are stated.
- RI-010: this list.
- RI-012: steps 4 and 6 add negative text checks.
- RI-015/RI-016: step 8 requires the env line and the BASE row.
- RI-003, RI-011, RI-013, RI-018: not affected (no change to the calendar, branch diff, realtest report or probe baseline).

`check_handoff output (run by the orchestrator 2026-12-09 23:45 UTC, exit 0; must say PASS):`
```
sources count (unique URLs in 01-research.md): 3
fact-check rows: 61
totals line: 61 rows -> 56 as-is, 4 fixed, 1 removed
PASS
```
