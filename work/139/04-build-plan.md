# 04 Build plan - 139
Fit verdict: FIT WITH CHANGES
Round 2 (2026-12-01, I1, after I2 stopped before building round 1): see "## Round 2" at the end. The verdict is unchanged. Round 1 text below is kept as written; where round 2 changes it, round 2 wins.

Fit check. The account (~$3k) is not affected: no ticker screen, no trade, no capital, no broker (01 "Fit"). No 001 rule the person follows changes, so no rule text changes (step 1a, item 001 duty: none). Existing code: the plan reads through `scripts/check_pipeline.py::_read` (L670-686) and `FENCE_OPEN` (L740) and adds no read call to check_pipeline.py, so test_read_census (tests/test_pipeline_check.py L4141-4163, 2 reads in check_pipeline.py only) is unchanged. `_md_lines` is not reused and not changed (its comment-before-fence order is the 077 gap, 03 step 9). The test imports check_pipeline the way tests/test_mutants.py L22-24 does (`spec_from_file_location`, own module name `check_pipeline_139`), and check_pipeline runs nothing at import (`if __name__ == "__main__":` L2864). tests/test_safety.py::test_no_committed_secrets reads every file under tests/, so it will also read the new fixture: 0 `APP_SECRET` in logs/recurring-issues.md today (Grep), and the orchestrator's 8c9d8b3 gate is for I2 to repeat on the stored copy (C5). Nothing already built conflicts with it.

Changes to 03 (why "WITH CHANGES"):
- C1 (scope; extra research 1): 03 step 3 scans `(REPO/".claude").rglob("*.md")`. Claude Code puts worktrees under `.claude/worktrees/<name>/` by default, so rglob would scan whole other checkouts (their work/ files, old copies of recurring-issues.md). Use the request's two globs, `.claude/agents/*.md` and `.claude/commands/*.md`. A pin `test_claude_md_dirs_in_scope` makes a new `.claude/<dir>/*.md` (e.g. rules/) fail until someone decides its scope. RI-017's `.claude/**` wording is narrowed to the request's wording. A1 owns that file (item 036), so the change is named in 05 for A1.
- C2 (edge case; extra research 2): a UTF-8 BOM. `_read` decodes with "utf-8", not "utf-8-sig", so a leading U+FEFF stays in the text, and `re.match(" {0,3}<!--")` misses `﻿<!--`. cmark-gfm skips the BOM on the first line, so the renderer would hide the file but the scanner would not report it. Fix: `_lines` drops one leading U+FEFF before splitting (line numbers unchanged). New fixture `bom_unclosed` and mutant M13. 0 BOMs in the 18 files today (Grep `\x{FEFF}`).
- C3 (order): problems are returned `sorted` by (line, kind). Inside an open comment, every `<!--` gives NESTED (03 decision 2), and the scanner adds UNCLOSED only at EOF. Without sorting, a later NESTED row would come before the L6 UNCLOSED and break 03 step 5's `problems[0]` assert. Whether the 8c9d8b3 copy has a mid-line `<!--` after L6 is not measured (the orchestrator's gate counted only line-start openers), so I2 adds `grep -c -- '<!--'` to the step 1 gate.
- C4 (absent-case tests made testable): 03's Missing inputs rows become helper functions that take a root or path (`scope_files`, `scan_paths`, `load_fixture`), so each absent case runs on tmp_path and never edits the repo.
- C5 (fixture gate): the orchestrator already ran, on 8c9d8b3, `grep -c -- '-->'` -> `0` and `grep -n '^ \{0,3\}<!--' | head -2` -> `6:<!-- Entry format:` (only line). I2 repeats these on the stored file and adds `sha256sum`, `wc -l`, `grep -c -- '<!--'` and `grep -c APP_SECRET` (must be 0), all pasted in 05. If either 03 value differs, stop (03 step 1).
- C6 (reopen rule labelled): 03 (v) rescans the rest of a closer line. In CommonMark that rest stays inside the same raw HTML block. Whether GitHub's output then hides later text is not measured, so the docstring calls (v) "strict, fails closed", the same as NESTED (the request's rule). This is not a renderer claim.

## Extra research (with sources)
1. Claude Code creates worktrees "under `.claude/worktrees/<name>/` at your repository root" by default, and subagent worktrees live there too ([code.claude.com/docs/en/worktrees](https://code.claude.com/docs/en/worktrees.md)). An rglob over `.claude` would read those checkouts. That gives C1.
2. cmark-gfm `blocks.c::S_process_line`: `// Skip UTF-8 BOM.` `if (parser->line_number == 0 && input.len >= 3 && memcmp(input.data, "\xef\xbb\xbf", 3) == 0) parser->offset += 3;`. The type 2 end check is `scan_html_block_end_2(input, parser->first_nonspace)` in `add_text_to_container` ([cmark-gfm 0.2.6 blocks.c](https://hackage-content-origin.haskell.org/package/cmark-gfm-0.2.6/candidate/src/cbits/blocks.c)). So GitHub's renderer library strips a BOM before it looks for a line-start `<!--`. That gives C2. BOM treatment is discussed upstream at [talk.commonmark.org 1832](https://talk.commonmark.org/t/treatment-of-unicode-bom-u-feff/1832).
3. Raw-HTML forms not checked, added to the docstring list (03 c9). A line-start `<!--` inside a type 1, 6 or 7 HTML block (e.g. after a `<div>` line with no blank line between) belongs to that block and is not a new type 2 start (CommonMark 0.31.2 §4.6, [spec](https://spec.commonmark.org/0.31.2/); the same source as 03 rows 1-3). The scanner reports it as an opener anyway, which fails closed. There are 0 such lines in the 18 files (03 F17/F18: all 11 openers at column 0, none after an HTML line). This is pinned by fixture `not_checked_after_div`.
4. A simpler method was considered and rejected: a stdlib `html.parser`-based check. It treats the whole file as HTML, so a code-span `<!--` (RI L188) becomes a comment. That is the RI-012 substring risk. A markdown parser dependency is ruled out by pyproject (03 F14). 03's line state machine stays.

## Files to create/change
1. Create `tests/md_comment_fixture_8c9d8b3_recurring_issues.md`: I2 writes it with `git show 8c9d8b3:logs/recurring-issues.md > tests/md_comment_fixture_8c9d8b3_recurring_issues.md` (exact bytes; precedent tests/conjuncts_fixture_122_05.md). Gate per C5, pasted in 05.
2. Create `tests/test_md_comments.py` (stdlib `re`, `importlib.util`, `pathlib`, pytest; Python 3.10 syntax; reads only through `cp._read`):
   - Module docstring: "CommonMark 0.31.2 §4.6 / GFM 0.29 type 2 HTML block rule" with the spec URLs (03 rows 1-4, 33-34, 42). Strict choices: NESTED, reopen (C6). Not-checked forms: mid-line `<!--`, `- <!--`, `> <!--`, stray `-->`, a `<!--` line inside a type 1/6/7 HTML block (fails closed), and container-indented openers (fail closed, 03 decision 3). BOM handling (C2). Scope and why not rglob (C1). Known gap: work/ and logs/audit/ are out of scope (03 step 9).
   - `cp = ...spec_from_file_location("check_pipeline_139", REPO / "scripts" / "check_pipeline.py")`; `from conftest import REPO`.
   - `OPENER = re.compile(r" {0,3}<!--")` (`.match` only); `HEADING = re.compile(r"## RI-\d{3}:")` (`.match` only); `TEMPLATE_HEADING = "## RI-<NNN>: <short name>"`.
   - `_lines(text) -> list[str]`: drop one leading `"﻿"` (C2); `text.split("\n")`; drop the final element when it is `""` (03 row 35: LF only, never `splitlines`).
   - `comment_scan(text) -> (problems, comment_lines, openers)`: 03 step 2 (i)-(vi) as written. The closer is `line.find("-->", p + 2)` on the opener line and `line.find("-->")` on later lines. NESTED is any `<!--` at index >= p+4 on the opener line, or anywhere on later lines, before the closer index. Reopen scans from the closer index + 3. Outside a comment, a fence open is `cp.FENCE_OPEN.fullmatch(line)`, with no backtick in a backtick info string, and the fence closer is the `_md_lines` regex (L758), copied. `problems` = `sorted` list of `(line, kind, end)` with kind `"UNCLOSED"` (end = last line number) or `"NESTED"` (end = line) (C3). `comment_lines` = set of opener..closer lines inclusive (to the last line for UNCLOSED). `openers` = count of comments opened.
   - `message(name, problem) -> str`: UNCLOSED `f"{name}:{n} <!-- never closed; hides L{n}-L{end}"`; NESTED `f"{name}:{n} <!-- inside an open comment (comments do not nest)"`.
   - `hidden_headings(text, comment_lines) -> (visible, hidden)`: line numbers of `HEADING.match` lines, split by membership.
   - `scope_files(root) -> (files, problems)`: `root/"logs"/"recurring-issues.md"` (missing -> `"missing: logs/recurring-issues.md"`), and `sorted(glob("*.md"))` of `templates`, `.claude/agents`, `.claude/commands`; an empty glob -> `f"no files under {dir}"`. Never rglob (C1).
   - `scan_paths(paths, root) -> (messages, openers)`: `text, why = cp._read(p)`; if `why`: message `f"{why} ({cp._UNREAD.get(cp._shown(p), '?')})"` and continue (never "no comments"); else run comment_scan and add `message(p.relative_to(root).as_posix(), x)` for each problem.
   - `load_fixture(path) -> (text, problem)`: `None, f"fixture missing: {path}"` when not a file; else `_read`, with an unreadable file reported the same way. Never `pytest.skip`.

No other file changes. RI-017 in logs/recurring-issues.md (status, the C1 wording) is A1's (item 036). 05 names it, together with 03 step 9's follow-up (work/*/*.md, logs/audit/*.md, `_md_lines` order, check_pipeline L357-360).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).
For this item: I2 runs `python3 scripts/check_pipeline.py --added '^(def _read|def _shown|FENCE_OPEN|_UNREAD)' -- scripts/check_pipeline.py` before building. A `k > 0` on any open branch means that branch changes a name this test imports, and I2 notes it in 05.

Tests in tests/test_md_comments.py (ids only):
- `test_repo_markdown_comments_closed`: `scope_files(REPO)` then `scan_paths`. Asserts 0 messages (all listed) and openers >= 11 (03 step 3).
- `test_scope_pins`: templates >= 8, .claude/agents >= 7, .claude/commands >= 2, recurring-issues present, 0 scope problems.
- `test_claude_md_dirs_in_scope`: the set of `REPO/".claude"/*/*.md` files equals the agents ∪ commands files (C1).
- `test_scope_ignores_worktrees`: in tmp_path, a valid scope tree plus `.claude/worktrees/x/.claude/agents/bad.md` holding `"<!-- x\n"`. Asserts scope_files does not list bad.md and scan_paths gives 0 messages (C1).
- `test_ri_headings_visible`: >= 17 visible, 0 hidden, and the `TEMPLATE_HEADING` line is in comment_lines (03 step 4).
- `test_hidden_heading_fixture`: `"<!--\n## RI-001: x\n"` gives hidden == [2].
- `test_8c9d8b3_copy_fails_at_line_6`: `load_fixture` gives no problem. The first problem is `(6, "UNCLOSED", <line count>)`, and its message starts with `logs/recurring-issues.md@8c9d8b3:6 `. hidden_headings gives > 0 hidden (03 step 5; request "Done").
- `test_closer_dropped_from_head_copy_fails_at_line_6`: the head text with its first line equal to `-->` removed gives a first problem `(6, "UNCLOSED", _)` (synthetic).
- `test_scan_fixture[<id>]`, one parametrized case per 03 Self-check string, plus C2 and research 3:
  - `unclosed`: `"a\nb\n<!-- x\nc\n"` -> [(3, UNCLOSED, 4)]
  - `three_space`, `four_space`, `tab`
  - `short_gt` (`<!-->`), `short_dash_gt` (`<!--->`)
  - `code_span_mid`, `code_span_start`
  - `backtick_fence`, `tilde_fence`, `unclosed_fence`, `fence_in_comment`
  - `nested_line`, `nested_inline`
  - `reopen_unclosed`, `reopen_closed`
  - `lf_only_formfeed`, `lf_only_after_multiline`
  - `daily_audit_shape` (opener L1, closer L4, 0 problems)
  - `bom_unclosed`: `"﻿<!-- x\nb\n"` -> [(1, UNCLOSED, 2)]
  - `not_checked_midline`, `not_checked_list`, `not_checked_quote`, `stray_closer` (0 problems each)
  - `not_checked_after_div`: `"<div>\n<!-- x\n"` -> [(2, UNCLOSED, 2)], fails closed, pinned as today's behaviour.

  Each expected value is the one in 03 Self-check rows 102-119.
- `test_message_format`: the exact UNCLOSED and NESTED strings.
- `test_missing_inputs[unreadable]`: a tmp `.md` of `b"<!-- \xff\n"` gives a message `"<path> unreadable (not UTF-8 at byte 5)"`, never 0 messages.
- `test_missing_inputs[empty_dir]`: tmp scope with an empty `.claude/commands` gives `"no files under .claude/commands"`.
- `test_missing_inputs[no_ri_file]`: tmp scope with no logs/recurring-issues.md gives `"missing: logs/recurring-issues.md"`.
- `test_missing_inputs[fixture_missing]`: `load_fixture(tmp_path/"none.md")` gives `"fixture missing: ..."`.

Checks:
- step 1 gate (C5).
- Full suite: 0 failed.
- `python3.11 -m py_compile tests/test_md_comments.py` (RI-008).
- Mutants via `python3 scripts/mutants.py --ref <build sha> --rows <scratch rows.json> --paths tests/test_md_comments.py` with PYTHONDONTWRITEBYTECODE=1 (RI-015/016; `Mutant base:` and `Mutant rows:` fields in 05). rows.json goes in the orchestrator's scratch dir, never in the repo.
- Conjunct rows per "Compound checks" below.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Decision 1: renderer-faithful opener, 0-3 spaces, outside fence and comment | `OPENER`, `comment_scan` (ii); fixtures three_space, four_space, tab, code_span_*; M4, M5, M12 |
| Decision 2: NESTED inside an open comment | `comment_scan` NESTED; nested_line, nested_inline; M6; problems sorted (C3) |
| Decision 3: containers not counted; 1-3 space under a list counted (fails closed) | docstring not-checked list; not_checked_list, not_checked_quote |
| Decision 4: heading pattern `^## RI-\d{3}:` | `HEADING`; test_ri_headings_visible; M7 |
| Decision 5: real 8c9d8b3 copy plus synthetic deletion | Files 1; test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_fails_at_line_6 |
| Decision 6: work/ and logs/audit/ out of scope | docstring known gap; 05 follow-up note (step 9) |
| Step 1 fixture by git show plus gate | Files 1; C5 gate (adds `<!--` count, line count, APP_SECRET 0) |
| Step 2 scanner (i)-(vi), LF-only lines, stdlib, 3.10 | `_lines`, `comment_scan`, `message`; changed by C2 (BOM) and C3 (sorted); C6 labels (v) as strict |
| Step 3 repo test, pins, `_read` | test_repo_markdown_comments_closed, test_scope_pins; changed by C1 (no rglob): test_claude_md_dirs_in_scope, test_scope_ignores_worktrees |
| Step 4 heading test | test_ri_headings_visible, test_hidden_heading_fixture |
| Step 5 8c9d8b3 and synthetic tests | as named; first problem after `sorted` (C3) |
| Step 6 named fixtures | test_scan_fixture ids above, plus bom_unclosed (C2) and not_checked_after_div (research 3) |
| Step 7 mutants M1-M12 | Mutant ids below, plus M13-M16 |
| Step 8 full suite and py_compile | Checks |
| Step 9 scope gap named in 05 | Files note; 05 Deviations |
| Prevention guardrail note (RI-017 GUARDED when merged and M1 killed on main) | Expected result; A1 owns the RI text (036) |
| Missing inputs: scoped file unreadable | `scan_paths`; test_missing_inputs[unreadable]; M15 |
| Missing inputs: scoped glob empty | `scope_files`; test_missing_inputs[empty_dir], [no_ri_file]; M16 |
| Missing inputs: 8c9d8b3 fixture missing | `load_fixture`; test_missing_inputs[fixture_missing] |
| Missing inputs: ticker screen inputs n/a | DROPPED: no ticker screen or trade in this item (03 row) |
| Self-check clauses c1-c10 | c1: three_space/four_space/tab/code_span/fences. c2: short_*/daily_audit_shape. c3: unclosed/8c9d8b3/synthetic. c4: nested_*. c5: reopen_*. c6: fence_in_comment. c7: backtick/tilde/unclosed_fence. c8: lf_only_*. c9: not_checked_* (plus after_div). c10: heading tests |
| Feasibility (scope as a filter): 18 of 18 files, 11 openers, 17 headings, dated 2026-11-30 in 03 | pinned by test_scope_pins (8/7/2/1), the openers >= 11 assert, and the headings >= 17 assert |
| 001 rule text the person follows | none changed (no slack, tolerance or cap) |

## Guardrail tests
- Feasibility: scope (03 step 3, "18 files, branch head 2026-11-30") → test_scope_pins (per-dir counts), test_claude_md_dirs_in_scope. Opener count 11 → `openers >= 11` in test_repo_markdown_comments_closed (M12). Headings 17 (2026-11-30) → test_ri_headings_visible `>= 17`.
- Missing inputs: scoped file text → test_missing_inputs[unreadable]. Scoped glob → test_missing_inputs[empty_dir], [no_ri_file]. 8c9d8b3 fixture → test_missing_inputs[fixture_missing].
- Compound checks: tests/test_md_comments.py::comment_scan, ::_lines, ::hidden_headings, ::scope_files, ::scan_paths, ::load_fixture → I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py tests/test_md_comments.py <function> and of the same command with --check 05; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125). Regex sources `OPENER`, `HEADING` (d1) get their atom rows the same way.
- Info rows: the orchestrator's 8c9d8b3 gate (`-->` count 0; only line-start opener L6) → supports 03 step 1 and request "Done". I2's repeat on the stored file must match word for word, else Deviation and back to R3.
- Guard flags: none (the plan adds no flag tuple).
- Mutant ids (each killed by the named test):
  - M1 (UNCLOSED never reported): unclosed, 8c9d8b3, synthetic
  - M2 (no fence tracking): backtick_fence
  - M3 (closer searched from p+4): short_gt
  - M4 (indent `\s*`): four_space, tab
  - M5 (`OPENER.search`): code_span_mid
  - M6 (no NESTED check): nested_line
  - M7 (heading `## RI-`): test_ri_headings_visible
  - M8 (fences tracked inside a comment): fence_in_comment
  - M9 (closer line rest not rescanned): reopen_unclosed
  - M10 (`splitlines()`): lf_only_formfeed
  - M11 (hidden_headings always visible): test_hidden_heading_fixture, 8c9d8b3
  - M12 (OPENER never matches): test_repo_markdown_comments_closed openers pin
  - M13 (no BOM strip): bom_unclosed
  - M14 (scope_files uses rglob): test_scope_ignores_worktrees
  - M15 (unreadable skipped silently): test_missing_inputs[unreadable]
  - M16 (empty glob not reported): test_missing_inputs[empty_dir]
  - M17 (problems not sorted): 8c9d8b3 only if the C5 `<!--` count shows a mid-line `<!--` after L6. Add a hand fixture `"<!-- a\n<!-- b\n"` asserting problems[0] == (1, UNCLOSED, 2) so M17 is killed either way.

## Expected result
- Branch head: tests/test_md_comments.py passes with 0 problems over 18 files and 11 openers. Full suite 0 failed. py_compile on 3.11 OK.
- The 8c9d8b3 copy fails at `logs/recurring-issues.md@8c9d8b3:6 <!-- never closed; hides L6-L<wc -l>`, and its RI headings are hidden, which meets request "Done".
- Every mutant id above is KILLED by its named test through scripts/mutants.py, with BASE exit 0 and the same ids in every row. Conjunct rows are covered (CHECK m + u = 0).
- RI-017 moves to GUARDED when 139 is merged and M1 is killed on main (A1).
- Recurring issues checked (open or ESCALATED):
  - RI-001 (ESCALATED): every scope count is computed and dated in 03 and pinned by a test; no "always".
  - RI-014 (OPEN): no git in the test; the fixture is stored bytes.
  - RI-016 (OPEN): mutants run only through scripts/mutants.py with BASE and the template fields.
  - RI-017 (OPEN): this item; this file has no line-start `<!--`.
- Also applied: RI-002 (absent inputs fail, never pass: C4 tests), RI-008, RI-012 (code-span negatives, M5), RI-015 (env per mutants.py), RI-006 (no typed mutant total).

Log fields: FIT WITH CHANGES | 2 files planned

## Round 2 (2026-12-01, I1, after I2 stopped before building round 1)
Fit verdict: FIT WITH CHANGES (unchanged). Files planned: the same 2 (fixture and tests/test_md_comments.py); nothing is built yet.

### What I2 found (relayed by the orchestrator; I2 wrote no file)
Round 1 (and 03 step 5 and step 7) expected `test_closer_dropped_from_head_copy_fails_at_line_6` to report `(6, "UNCLOSED", _)`. That outcome was asserted, never computed. At head, logs/recurring-issues.md has `-->` on L13, L187, L188 and L191 (my Grep, 2026-12-01: `-->` at 13, 187, 188, 191; line-start `<!--` only at L6; 17 `## RI-\d{3}:` headings at L15-L185). L187, L188 and L191 sit inside backticks in the RI-017 entry. Under the type 2 rule that 03 and this plan use (the comment ends at the first later line that contains `-->`; backticks do not count inside a raw HTML block), removing L13 makes old L187 the closer. I2 measured on the draft at beaac7a: `problems [] openers 1 comment lines 6 - 186 count 181`, `visible [] hidden [14, 31, 56, 67, 77, 85, 93, 110, 117, 127, 141, 148, 153, 161, 169, 176, 184]`. My Grep line numbers, shifted down by 1 after the deletion, give the same: closer at new L186, the 17 headings at new L14-L184, all hidden.

Stated plainly: **at branch head, the comment scan alone does not catch the dropped-closer shape.** It reports 0 problems. Only the heading check catches it: on the real file, `test_ri_headings_visible` fails with 17 hidden headings. The UNCLOSED report at L6 comes only from the real 8c9d8b3 copy (0 `-->` in the whole file, C5 gate). The request's "Done" ("fails naming the file and line 6") is met by `test_8c9d8b3_copy_fails_at_line_6`, not by the synthetic case.

The renderer agrees with the scan, so this is not a scanner bug. CommonMark 0.31.2 §4.6 ends a type 2 block at "a line that contains the string `-->`" ([spec](https://spec.commonmark.org/0.31.2/), 03 row 1, VERIFIED). Content inside an HTML block is raw, so it is not parsed for code spans. GitHub would also end the comment at old L187 and hide the RI-001 to RI-017 headings above it. So the right check for this shape is the heading check.

### Changes in round 2
- C7 (synthetic test; changes 03 step 5, step 7 M1 row, Self-check c3): I took I2's option 1 (keep the test, assert what the rule gives) and made the expected values derived, not literal, because A1 edits logs/recurring-issues.md daily and old L187 will move. Rename the test to `test_closer_dropped_from_head_copy_hides_headings`. Body:
  1. `lines = _lines(<head text read through cp._read>)`; assert `OPENER.match(lines[5])` and `"-->" not in lines[5]` (the L6 opener, and no same-line closer). `i = lines.index("-->")` and `del lines[i]` (today i = 12, old L13). `text = "\n".join(lines) + "\n"`.
  2. Independent expected closer, written in the test without calling comment_scan: `end = next((k for k in range(7, len(lines) + 1) if "-->" in lines[k - 1]), None)`.
  3. `problems, comment_lines, _ = comment_scan(text)`.
  4. If `end is None`: assert `problems[0] == (6, "UNCLOSED", len(lines))` (the truly unclosed case). Otherwise: assert no problem has line 6, and `set(range(6, end + 1)) <= comment_lines`.
  5. Always: `visible, hidden = hidden_headings(text, comment_lines)`; assert `hidden` (non-empty). This is the assert that makes the dropped closer fail somewhere, and it names the lines.
  6. A comment in the test, dated: "2026-12-01 head: end = 186 (old L187, the backticked `-->` in RI-017), problems [], comment L6-L186 (181 lines), 17 of 17 headings hidden. The scan alone does not catch this shape here; test_ri_headings_visible does."
  I2 pastes in 05 the measured values at the build sha: `end`, problems, the comment range and the hidden list. If `end` is not 186, or hidden is not the 17 lines above, I2 records a Deviation with the reason (for example, a later A1 edit of the file), not a fix.
  I rejected option 2 (strip every later `-->` so the case is truly UNCLOSED). It would only repeat the 8c9d8b3 case, which is real bytes with 0 closers, and it would hide the behaviour of today's file. I also rejected option 3 (drop the test), because the test pins the renderer-faithful closer rule on real text (M18 below).
- C8 (new hand fixture; extra research below): `test_scan_fixture[closer_in_code_span]`: `"<!-- a\nx `-->` y\n## RI-001: z\n"` -> `[]` (the comment closes at L2 even though `-->` is inside backticks). A second assert in `test_hidden_heading_fixture`, or a new `test_heading_after_code_span_closer`: for that text, hidden_headings gives visible == [3], hidden == []. This pins, on a 3-line string, the same rule the synthetic test depends on.
- C9 (M1 row fixed): M1 (UNCLOSED never reported) is killed by `unclosed`, `three_space`, `reopen_unclosed`, `bom_unclosed`, `not_checked_after_div`, the M17 hand fixture and `test_8c9d8b3_copy_fails_at_line_6`. It is **not** killed by the synthetic test: under M1 the synthetic case still gives no problem at L6 (end = 186), so the test passes. Round 1's "unclosed, 8c9d8b3, synthetic" is wrong in its third name, and so is 03 step 7's M1 entry.
- C10 (new mutant): M18 (closer `-->` not counted when it is inside backticks, for example by skipping a `-->` that has a backtick just before it). Killed by `closer_in_code_span` (gives `[(1, UNCLOSED, 3)]`) and by `test_closer_dropped_from_head_copy_hides_headings` (the comment runs to EOF, so a problem at L6 appears while `end` = 186). M11 (hidden_headings always visible) is also killed by the synthetic test (assert 5), in addition to round 1's names.
- C11 (note for A1 in 05; no RI edit by 139, item 036): RI-017's text holds three literal `-->` (L187, L188, L191). Because of them, the RI file's own dropped-closer shape is caught by the heading check, not by UNCLOSED. RI-017's GUARDED condition ("its test fails on a file with an unclosed comment") is still met by the 8c9d8b3 copy and M1. A1 may want to word it as "the 8c9d8b3 copy fails at L6, and a dropped closer at head hides headings". This is A1's call.

### Extra research (round 2)
- CommonMark 0.31.2 §4.6, end condition 2: "line contains the string `-->`" ([spec](https://spec.commonmark.org/0.31.2/)). HTML block lines are passed through as raw HTML, and inline parsing (code spans included) is not applied to them. The same section is the source for 03 rows 1 and 33. So the backticked `-->` on old L187 closes the comment for GitHub too. That gives C8 and M18.
- cmark-gfm: the type 2 end check is `scan_html_block_end_2(input, parser->first_nonspace)` on the whole line ([cmark-gfm 0.2.6 blocks.c](https://hackage-content-origin.haskell.org/package/cmark-gfm-0.2.6/candidate/src/cbits/blocks.c), round 1 research 2). It has no code-span exception.

### Tests changed (ids only; all other round 1 tests stand)
- `test_closer_dropped_from_head_copy_fails_at_line_6` → `test_closer_dropped_from_head_copy_hides_headings` (C7).
- `test_scan_fixture[closer_in_code_span]` (C8) and `test_heading_after_code_span_closer` (C8).
- `test_8c9d8b3_copy_fails_at_line_6` is unchanged. It is now named as the only test that pins UNCLOSED at L6 on real bytes.

### Rule trace (round 2 rows; they replace the round 1 rows with the same name)
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Decision 5: real 8c9d8b3 copy plus synthetic deletion | Files 1; test_8c9d8b3_copy_fails_at_line_6 (UNCLOSED L6); test_closer_dropped_from_head_copy_hides_headings (C7: 0 problems at head, caught by hidden headings) |
| Step 5 8c9d8b3 and synthetic tests | 8c9d8b3 as round 1. Synthetic: 03's "problems[0] at line 6, UNCLOSED" is changed by C7, because it was never computed and is false at head (I2, beaac7a; my Grep 2026-12-01) |
| Step 7 mutants M1-M12 | Round 1 ids plus M13-M18; M1's killers per C9 (synthetic removed); M18 per C10 |
| Self-check c3 "no closer: UNCLOSED at the opener" | unclosed, bom_unclosed, 8c9d8b3; the synthetic case is not a c3 case at head (it has a closer at new L186). It is c2 ("closed by the first `-->`") on real text, plus closer_in_code_span |
| Self-check c2 "closed by the first `-->` ..., own line included" | round 1 fixtures plus closer_in_code_span (C8) and the synthetic test (C7) |
| Feasibility, synthetic case: dated count | 2026-12-01 head: 1 opener, comment L6-L186 (181 lines), 0 problems, 17 of 17 headings hidden (I2 at beaac7a; my Grep line numbers agree). Pinned by the derived asserts in C7 (non-zero hidden), not by literals |

### Mutant ids (round 2; replaces round 1's M1 and M11 lines, adds M18; M2-M10 and M12-M17 unchanged)
- M1 (UNCLOSED never reported): unclosed, three_space, reopen_unclosed, bom_unclosed, not_checked_after_div, M17 hand fixture, test_8c9d8b3_copy_fails_at_line_6. Not the synthetic test.
- M11 (hidden_headings always visible): test_hidden_heading_fixture, test_8c9d8b3_copy_fails_at_line_6, test_closer_dropped_from_head_copy_hides_headings.
- M18 (backticked `-->` not counted as a closer): closer_in_code_span, test_closer_dropped_from_head_copy_hides_headings.

### Expected result (round 2)
- Branch head: as round 1. Also, `test_closer_dropped_from_head_copy_hides_headings` passes with end = 186, problems [], and 17 hidden headings (values pasted in 05), and the round 1 conjunct and mutant checks hold with the C9/C10 rows.
- The 8c9d8b3 copy: as round 1 (I2's draft gate: sha256 9fdf2ecae3e99fb7f98b55a51b61080d45d93c4ce6c2213769a7d81be2dad55d, 175 lines, 0 closers, only line-start opener L6; I2 re-pastes these in 05 from the build).
- I2's draft conjunct keys (comment_scan 39, _lines 2, hidden_headings 5, scope_files 2, scan_paths 1, load_fixture 2) are re-printed by `scripts/conjuncts.py` at the build. C7/C8 add no function, so comment_scan's count should not change. If it changes, the printed count is used, never this one.

### Recurring issues checked (round 2; open or ESCALATED)
- RI-001 (ESCALATED, checked): this round's defect is RI-001-shaped. 03 step 5 and round 1 claimed an outcome (synthetic → UNCLOSED) that nobody computed. I2 caught it before building. The synthetic case now has a dated, measured count, and its asserts are derived from the file. Near miss, not counted, for A1 to judge.
- RI-014 (OPEN, checked): the test still runs no git. The synthetic test reads the working-tree file through `cp._read`.
- RI-016 (OPEN, checked): M18 and the M1/M11 rows run only through scripts/mutants.py with BASE exit 0 and the same ids per row.
- RI-017 (OPEN, checked): this item. C11 names the limit of the scan for A1. This file has no line-start `<!--`, and every `-->` in it is mid-line.
- Also applied: RI-005 (03's number was re-checked against its own rule), RI-006 (no typed mutant total), RI-010 (I typed no log line; this file ends with the Log fields line), RI-012 (closer_in_code_span is a code-span negative on the closer side).

Log fields: FIT WITH CHANGES | 2 files planned
