# 04 Build plan - 139
Fit verdict: FIT WITH CHANGES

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
