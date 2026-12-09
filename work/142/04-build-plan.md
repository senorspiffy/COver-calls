# 04 Build plan - 142
Fit verdict: FIT WITH CHANGES

Notation (as in 01-03): this file never writes the literal HTML comment delimiters. OPENER (O) = less-than, `!`, `-`, `-`; CLOSER (C) = `-`, `-`, greater-than. In Python they are `MD_OPEN = "\x3c!--"` and `MD_CLOSE = "--\x3e"` (new module constants), and in test fixtures `O, C = "\x3c!--", "--\x3e"`. `F` in fixtures is a three-backtick fence string.

Fit check. This is a tooling item: no ticker, order, ccbot/ or config/ change, so the $3k account and the strategy rules are not touched (01 Fit). It suits the existing code: `_md_lines` keeps its signature and its return shape `(rows, open_at_end)`, and its 11 callers in check_pipeline.py plus the conjuncts.py L443 caller are unchanged. It conflicts with nothing built, but it does change two documented meanings, and the same plan updates both (Files, item 3): (i) the ADOPTS BAD_LINE `line <n>` and the `mutant_base_problems` `line {j + 1}` become the file's real line numbers, where today they are "row of the text with HTML comments dropped" (module docstring L318-319, function docstring L1172-1173); (ii) the item-077 limit paragraph at L389-392 ("comments are dropped before fences are tracked ...") is closed. Grep 2026-12-09: no test fixture puts a multi-line comment before a BAD_LINE or a `Mutant base:` line (the only commented Adopts fixture, test L8554, is single-line, and "line 10" stays line 10). No `.claude/` or `templates/` text names `_md_lines` or "comments dropped" (Grep 2026-12-09), so no rule a person or agent follows changes.

Changes to 03 (why FIT WITH CHANGES):
- C1, new rule clause R-e2: an inline OPENER on an ATX heading line closes only on that line, with no look-ahead. CommonMark §4.2 makes an ATX heading one line ("The opening sequence of `#` characters must be followed by spaces or tabs, or by the end of line"), and 01 F15 (verified in 03) says opener and closer must be in one block. Without C1, `## a O b` / `c C` hides line 2, which neither cmark nor GitHub does. Pinned by F26 (ATX line) and F28 (a `#` mid-line is not a heading).
- C2, code shape: four small top-level functions (`_fence_open`, `_para_end`, `_md_inline`, `_md_lines`), plus constants `MD_OPEN`, `MD_CLOSE`, `BLOCK_OPEN`, `ATX`, `TICKS`. The delimiters are written as escapes, so no line of check_pipeline.py holds a literal OPENER. That way the lister's segments and 05/06 mutant tables never carry one (they would be hidden by the new reader, see C6). `_md_inline`'s loop is bounded (`for _ in range(len(s) + 1)`, then `raise RuntimeError`). Reason: scripts/mutants.py scores a timed-out row as `ERROR (timeout ...)`, never KILLED (mutants.py L362-367). Several listed mutants (e.g. `elif k == -1` to `!=`) would otherwise loop forever and turn every row in the selection into ERROR. With the bound they raise, and the fixture fails. Every pass of the unmutated loop moves `i` forward by at least 1, so the bound is never reached (pinned by all 40 fixtures and step 3a over the real tree).
- C3, fixtures: 03's F1-F17 are kept word for word. F18-F40 are added so that every lister key and hand row has a named killer, every docstring claim has a fixture (claim table below), and the shapes I3 probed on 140/141 are covered: several openers on one line (F10), double-backtick spans (F3, F31, F32), an unclosed span across lines (F16), fence edges (F24, F25, F29, F30, F34, F35).
- C4, mutants: 03's Table B (M1-M20) is replaced by the conjuncts.py key table (every key, predicted killer) plus hand rows. The map below sends each M-row to its key or hand row. M1 (the old body) is not run as a row: step 1's red run on the base code is that check (27 of 40 fixtures red).
- C5, named gap G8 (new): a leading U+FEFF is not dropped, so a BOM line is never a block opener. Grep 2026-12-09: 0 scoped md files start with U+FEFF. Pinned by F40.
- C6, notation duty for 05/06 (I2/I3): never write a literal OPENER outside a backtick span in 05/06 prose or tables. After 142, check_pipeline reads them as GitHub does: an inline OPENER with a CLOSER on a later line of the same paragraph hides those lines, including mutant-table rows. That would surface as MISSING in `conjuncts.py --check` and as a table count error. Use OPENER/CLOSER, or `MD_OPEN`/`MD_CLOSE`.

## Extra research (with sources)
1. ATX headings, CommonMark 0.31.2 §4.2 (https://spec.commonmark.org/0.31.2/, WebFetch 2026-12-09, stored copy 2026-12-08): "The opening `#` character may be preceded by up to three spaces of indentation."; "The opening sequence of `#` characters must be followed by spaces or tabs, or by the end of line."; "More than six `#` characters is not a heading" (`####### foo` renders as a paragraph); `#5 bolt` and `#hashtag` are paragraphs. These set `ATX = re.compile(r" {0,3}#{1,6}(?:[ \t]|$)")` and fixtures F21 (`##` alone ends the paragraph), F22 (`#` then a tab ends it), F23 (`#x`, `####### y` and 4-space `# z` do not). The page shows no multi-line ATX heading (multi-line content is §4.3 setext only). With 03 F15 (one block), that gives C1.
2. Python `re` (https://docs.python.org/3/library/re.html, stored copy 2026-12-08): "(Dot.) In the default mode, this matches any character except a newline." So `FENCE_OPEN.fullmatch` and `.match` agree on every `str.splitlines()` row, because a row never holds `\n` (equivalence E1). Pattern.search `pos`: "the `'^'` pattern character matches at the real beginning of the string ... but not necessarily at the index where the search is to start". TICKS has no `^`, so `TICKS.search(s, i)` is safe from any `i`. finditer's `pos` "limit[s] the search region like for search()".
3. scripts/mutants.py (repo, read 2026-12-09): `--timeout` default 600; `_row_verdict` gives `ERROR (timeout <n> s)` first, so a looping mutant is never KILLED. This is the reason for C2's bound.
4. scripts/conjuncts.py rules c1-c7, d, e (repo): used to predict the key table below. `.find`, `.finditer`, `.strip(" \t")` (has an argument), `len`, `next`, `range`, `bool` and `_helper(...)` calls are NOT LISTED other-calls. `.match`/`.search`/`.fullmatch` are listed (to-<other two>). Patterns holding `{` are one `np@<Name>.1:hand` key. `TICKS` (`` `+ ``) tokenizes to one quantified literal: `re@TICKS.1:drop`, `:star`, `:opt`.
5. Repo greps, 2026-12-09: 0 md files deeper than `work/*/*.md` (Glob `work/*/*/**/*.md`), so `*/*.md` loses nothing today; 0 scoped files start with U+FEFF; 22 line-start OPENER lines in work/ (as 03); no test fixture pins a row number after a multi-line comment (the commented test inputs at L2303, L8112, L8554, test_real_data_field L17/L400 and test_recap_check L44 are single-line, block-shaped, or not `_md_lines` inputs).

## Files to create/change
1. scripts/check_pipeline.py: replace `_md_lines` (L779-799) with the code below; add the constants and three helpers just above it (after `FENCE_OPEN`, L776). The fence closer regex, the `mark`/`in` states and `open_at_end` (fence still open) are unchanged.

```python
MD_OPEN, MD_CLOSE = "\x3c!--", "--\x3e"        # item 142: HTML comment delimiters, escaped (RI-017)
BLOCK_OPEN = re.compile(r" {0,3}\x3c!--")      # .match only (item 142 R-c): a line-start comment opener
ATX = re.compile(r" {0,3}#{1,6}(?:[ \t]|$)")   # .match only (item 142 R-f, C1): an ATX heading line
TICKS = re.compile(r"`+")                      # .search/.finditer only (item 142 R-e): a backtick string


def _fence_open(line):
    """Item 077: (char, n) when `line` opens a code fence (FENCE_OPEN; a backtick opener's info string may not
    hold a backtick), else None. Shared by _md_lines and _para_end (item 142)."""
    m = FENCE_OPEN.fullmatch(line)
    return (m[1][0], len(m[1])) if m and not (m[1][0] == "`" and "`" in m[2]) else None


def _para_end(line):
    """Item 142 R-f: True when `line` ends a paragraph for an inline comment: blank (spaces/tabs only), a
    fence opener, a line-start comment opener (BLOCK_OPEN) or an ATX heading (ATX)."""
    return bool(not line.strip(" \t") or _fence_open(line) or BLOCK_OPEN.match(line) or ATX.match(line))


def _md_inline(lines, j, i, kept):
    """Item 142 R-e: (kept, end) for lines[j] read from index i; kept is the row's text so far. <R-e, R-e2
    text from the docstring list below>. end is None when the row ends outside a comment, else (x, c): an
    inline comment opened on row j closes at index c of the later line x. Each pass moves i forward, so the
    loop bound is never reached (RuntimeError marks a broken invariant)."""
    s = lines[j]
    for _ in range(len(s) + 1):
        k, t = s.find(MD_OPEN, i), TICKS.search(s, i)
        if t is not None and (k == -1 or t.start() < k):
            close = next((u for u in TICKS.finditer(s, t.end()) if len(u[0]) == len(t[0])), None)
            stop = t.end() if close is None else close.end()
            kept, i = kept + s[i:stop], stop
        elif k == -1:
            return kept + s[i:], None
        elif (c := s.find(MD_CLOSE, k + 4)) != -1:
            kept, i = kept + s[i:k], c + 3
        else:
            x = None if ATX.match(s) else next(
                (x for x in range(j + 1, len(lines)) if _para_end(lines[x]) or MD_CLOSE in lines[x]), None)
            if x is not None and not _para_end(lines[x]):
                return kept + s[i:k], (x, lines[x].find(MD_CLOSE))
            kept, i = kept + s[i:k + 4], k + 4
    raise RuntimeError(f"_md_inline: no progress on line {j + 1} (item 142)")


def _md_lines(text):
    """<docstring: see the list below>"""
    lines = text.splitlines()
    rows, char, n, j = [], None, 0, 0
    while j < len(lines):
        line = lines[j]
        if char is not None:
            if re.fullmatch(rf" {{0,3}}{re.escape(char)}{{{n},}}[ \t]*", line):
                char = None
                rows.append((line, "mark"))
            else:
                rows.append((line, "in"))
            j += 1
            continue
        fence, m = _fence_open(line), BLOCK_OPEN.match(line)
        if fence is not None:
            char, n = fence
            rows.append((line, "mark"))
            j += 1
            continue
        if m is None:
            kept, end = _md_inline(lines, j, 0, "")
        else:
            p = m.end() - 4
            c = line.find(MD_CLOSE, p + 2)
            if c != -1:
                kept, end = _md_inline(lines, j, c + 3, line[:p])
            else:
                x = next((x for x in range(j + 1, len(lines)) if MD_CLOSE in lines[x]), None)
                if x is None:
                    rows += [(line[:p], "out")] + [("", "out")] * (len(lines) - j - 1)
                    break
                kept, end = line[:p], (x, lines[x].find(MD_CLOSE))
        while end is not None:
            rows += [(kept, "out")] + [("", "out")] * (end[0] - j - 1)
            j = end[0]
            kept, end = _md_inline(lines, j, end[1] + 3, "")
        rows.append((kept, "out"))
        j += 1
    return rows, char is not None
```
   I traced the code by hand against all 40 fixtures in the Tests section; I have no shell. I2 may change the code. Any change is a 05 Deviation, and the lister is re-run so the key table follows the code.

   `_md_lines` docstring, in this order. Every clause names its fixture ids so I3 can probe it (claim table below):
   - Return value: `([(line, state)], open_at_end)`; states `out`/`mark`/`in` as today; open_at_end = a fence is still open (an unclosed comment does not set it: F9).
   - R-a, R-b (fences first; `_fence_open`; the fence closer as today), R-c (BLOCK_OPEN at p; first CLOSER at index >= p+2 on the line, else the first later line holding CLOSER; backticks not read; unclosed hides to the last line; the text before p is kept), R-d, R-e, R-e2 (C1), R-f, R-g, each as 03 Decision 2 words it.
   - Gaps G1-G7 as 03 words them, and G8 (C5), each with its pinning fixture or "stated, not pinned".
   - "Comment text is deleted but its row is kept, so row n is line n (item 142); callers that report a row number report the file's line."
2. scripts/check_pipeline.py docstrings (same commit): module docstring L316-319 ADOPTS (c1): "(n = 1-based line of the text with HTML comments dropped, as _md_lines gives it)" becomes "(n = the 1-based line of request.md; _md_lines keeps one row per line, item 142)". L389-392 REAL-DATA FIELD: the sentence "comments are dropped before fences are tracked, so a ... inside a fence with no ... on its line hides text to the next ..." becomes "fences are tracked before comments (item 142, _md_lines R-b)". The list-item and blockquote clause stays. `mutant_base_problems` L1172-1173: "(1-based; HTML comments dropped first)" becomes "(1-based line of the file; item 142)". Other "HTML comments dropped" wording (L1108, L1165, L1781) stays true and is left alone.
3. tests/test_pipeline_check.py: new `MD_FIXTURES` dict and parametrized `test_md_lines_comment_rules` (ids = fixture names, F1's id contains `reconstructed (138/06 L190)`), plus `test_md_lines_readers_on_f1_f11` (F1: `_i3_verdict_text` is `("PASS", "none")` and `_suite_lines` is `["1 passed in 0.01s"]`; F11: `_adopt_rows` is `[(4, "0"*40)]`). Both names contain `md_lines`, so `-k md_lines` selects them.
4. tests/test_md_comments.py:
   - `WIDE_SCOPE = (("work", "*/*.md"), ("logs/audit", "*.md"))`. `scope_files` loops over `(*((d, "*.md") for d in SCOPE_DIRS), *WIDE_SCOPE)` and keeps the `no files under <d>` message.
   - `test_repo_markdown_comments_closed`: split `files` into new (under a WIDE_SCOPE dir, `REPO / d in p.parents`) and old; `scan_paths` each; assert both message lists are empty, old openers `>= 11`, new openers `>= 20`; print `<n> new-scope files, <m> openers`.
   - `test_scope_pins`: count with `REPO / d in p.parents` and add ("work", 1129) and ("logs/audit", 120).
   - `_scope_tree` writes `work/001/a.md` and `logs/audit/a.md` too. `test_scope_ignores_worktrees`: `len(files) == 6`, and it also writes `work/x.md` and `work/001/sub/y.md`, each holding an unclosed O, and asserts that neither is in files (glob depth claim).
   - SCAN_FIXTURES `reopen_short`: `f"{O} a {C}{O}>\nok\n"` with `[]`. `test_reopen_counts_two_openers`: `comment_scan(that)[2] == 2`.
   - `test_scan_paths_names_relative_path`: `tmp/d/a.md` holding `f"{O} x\n"`, so `scan_paths([p], tmp)[0][0].startswith("d/a.md:1 ")`.
   - MISSING gets `missing_dir` (`_scope_tree`, then `shutil.rmtree(tmp/.claude/commands)`, expected `["no files under .claude/commands"]`), `empty_work` (skip `work/001/a.md`, expected `["no files under work"]`) and `empty_audit` (skip `logs/audit/a.md`, expected `["no files under logs/audit"]`).
   - In `test_closer_dropped_from_head_copy_hides_headings`, before `lines.index`: `assert "--\x3e" in lines, f"{RI}: no line equal to the closer"`.
   - `test_md_lines_keeps_line_numbers` (03 step 3a) and `test_md_lines_agrees_with_comment_scan` (03 step 3b; files with `t.splitlines()` count != `_lines(t)` count are left out only after asserting they hold one of `"\x0b\x0c\x1c\x1d\x1e\x85  "`, and the list is printed).
   - Docstring: Scope gets the two globs; the "Known gap" sentence (L40-41) becomes "Closed by item 142: work/*/*.md and logs/audit/*.md are in scope, and check_pipeline._md_lines tracks fences before comments."

No template, agent, ccbot/ or config/ file changes (03 Decision 5).

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).
For 142, I2 runs `--added '_md_lines|comment_scan|scope_files' -- scripts/check_pipeline.py scripts/conjuncts.py tests/test_md_comments.py` and pastes it. C5's open branches are claude/project-thread-f64g3k and claude/wheel-realtest-147. k > 0 on either means a caller or edit outside this plan: stop and say so in 05.

T1, fixtures (`O, C = "\x3c!--", "--\x3e"`, `V = "Verdict: PASS (round 1)"`, `F` = three backticks; `same` = every `text.splitlines()` line as an `out` row; open_at_end False unless stated; R/G = red/green on the base code, traced from today's `re.sub` and then split):
```
F1  reconstructed (138/06 L190): "# 06\nProse `{O}` here.\nVerdict: PASS (round 1; earlier rounds: none)\nSent back to: none\nSuite: 1 passed in 0.01s\nMore `{C}` prose.\n" -> same      R
F2  "``x`` {O} y\n{V}\nz {C}\n"                 -> out("``x`` ", "", "")                  R
F3  "`` {O} `` b\n{V}\n{C}\n"                   -> same                                   R
F4  "a ` {O} b\n{V}\nc {C}\n"                   -> out("a ` ", "", "")                    R
F5  "see {O} x\n\n{V}\ny {C}\n"                 -> same                                   R
F6  "{F}\n{O}\n{F}\n{V}\n{C}\n"                 -> mark, in, mark, out V, out C            R
F7  "a `x\n{O}\n{V}\n{C} `y`\n"                 -> out("a `x", "", "", " `y`")            R
F8  "{O} a\nx `{C}` y\n{V}\n"                   -> out("", "` y", V)                      R
F9  "{O} x\n{V}\n"                              -> out("", "")                            R
F10 "`{O}` and {O} x {C} and {O} y {C} z\n"     -> out("`{O}` and  and  z")               R
F11 "{O}\na\n{C}\nAdopts: " + "0"*40 + "\n"     -> out("", "", "", "Adopts: 000...")      R
F12 "{O}>\n{V}\n{C}\n"                          -> out("", V, C)                          R
F13 "a {O} b\n## H\nc {C}\n"                    -> same                                   R
F14 "a {O} b\n{F}\nc {C}\n{F}\n"                -> out, mark, in, mark                    R
F15 "    {O} x {C}\n"                           -> out("    ")                            G (G2)
F16 "x `a\nb {O} c` d {C}\n"                    -> out("x `a", "b ")                      G (G1)
F17 "a {O} b\n{O} c {C}\nd {C}\n"               -> out("a {O} b", "", "d {C}")            R
F18 "   {O} x\n\nz\n"                           -> out("   ", "", "")                     R
F19 "    {O} x\n\nz\n"                          -> same                                   G
F20 "a {O} b\nc {O} d # e {C}\n"                -> out("a ", "")                          R
F21 "a {O} b\n##\nc {C}\n"                      -> same                                   R
F22 "a {O} b\n#\tH\nc {C}\n"                    -> same                                   R
F23 "a {O} b\n#x\n####### y\n    # z\nc {C}\n"  -> out("a ", "", "", "", "")              R
F24 "x {F}\ny\n"                                -> same                                   G
F25 "   {F}\n{O} x\n   {F}\nz\n"                -> mark, in, mark, out                    G
F26 "## a {O} b\nc {C}\n"                       -> same                                   R
F27 "a {O}> b {C}\n"                            -> out("a ")                              G
F28 "a # b {O} c\nd {C}\n"                      -> out("a # b ", "")                      R
F29 "{F}\n{F}py\na {F}\n{F}\n"                  -> mark, in, in, mark                     G
F30 "````\n```\n````\n"                         -> mark, in, mark                         G
F31 "`` x ` {O} y `` {C}\n"                     -> same                                   R
F32 "` x `` {O} y ` {C}\n"                      -> same                                   R
F33 "a {O} b\nc\n"                              -> same                                   G
F34 "{F}a`\n{O} x\n"                            -> out("{F}a`", "")                       R
F35 "~~~a`\n{O} x\n~~~\n"                       -> mark, in, mark                         G
F36 "{O} a --!>\nb\n"                           -> out("", "")                            R (G5)
F37 "a {O}> b\nc\n"                             -> same                                   G (G4)
F38 "- {O} a\nb {C}\n"                          -> out("- ", "")                          R (G3)
F39 "a\x0cb\nc\n"                               -> out("a", "b", "c")                     G (G7)
F40 "﻿{O} x\ny\n"                          -> same                                   G (G8)
```
Red-first count: R = F1-F14 (14) + F17, F18, F20, F21, F22, F23, F26, F28, F31, F32, F34, F36, F38 (13) = 27; G = F15, F16, F19, F24, F25, F27, F29, F30, F33, F35, F37, F39, F40 = 13; 27 + 13 = 40. I2 pastes the base run: expected `27 failed, 13 passed` for `-k md_lines_comment_rules`, and `test_md_lines_readers_on_f1_f11` fails on base (F1 verdict `(None, None)`, F11 `[(2, ...)]`).

Claim table (docstring clause → fixture; I3 probes each):
- One row per line → F11, F39, T3a. Fences first, fenced O inert → F6, F25. Fence opener edges → F24 (mid-line), F25 (3 spaces), F34 (backtick info), F35 (tilde info), F29 (closer with text), F30 (short closer). open_at_end = fence only → F9 (unclosed comment, False), F14.
- R-c: 0-3 spaces → F18 (3), F19 and F15 (4); closer at >= p+2 → F12; later line → F7, F8, F11; backticks not read in a block → F8; unclosed to the last line → F9, F18; text before p kept → F18.
- R-d → F7 (`" `y`"`), F8, F10. R-e: equal-length spans → F3, F31 (shorter run inside), F32 (longer run inside); unmatched backtick is text → F4, F16 line 1; inline close at >= k+4 → F27; later line → F2, F20, F28; no closer is text → F5, F33; first start wins → F1, F16 line 2. R-e2 (C1) → F26, F28.
- R-f ends: blank F5; fence F14; line-start O F17; ATX F13, F21 (`##` + end), F22 (`#` + tab); non-ends F23 (`#x`, seven `#`, 4-space `#`), F20 (a mid-line O and `#` on the next line). R-g → F2, F9, F11.
- G1 F16, G2 F15, G3 F38, G4 F37, G5 F36, G6 F7, G7 F39, G8 F40.

T2, the 03 step 2 regression set: unchanged and passing: test_i3_verdict_reader (all fence params, L2303), the L4060, L5780 and L8839 users, test_loop_form_in_rule_files, tests/test_real_data_field.py, the tests/conjuncts_fixture_122.py users, test_adopt_t12 (`line 10`).

T3, real tree (tests/test_md_comments.py): 3a fails on base for any file with a multi-line comment (e.g. templates/daily-audit.md L3-L6) and passes after the build. 3b passes; I2 pastes the printed exclusion list (at most the 9 files in 03 G7) and the run time of the two tests.

T4, scope: `0 messages`; the printed new-part count `1249 new-scope files, 20 openers` or more (C2, 08:34 UTC; more if items were added since). Pins 1129/120.

T5, 139 extras: reopen_short, reopen count 2, relative path, missing_dir, empty_work, empty_audit, the ValueError assert. All pass at head.

T6, effect gate (03 step 6, copied whole, stop rule unchanged): (a) rows diff of base vs new `_md_lines` over every scoped file, as the whole list plus totals; (b) same tree, whole `diff -u` of `python3 <scratch>/old_cp.py` vs `python3 scripts/check_pipeline.py`, with both exit codes; (c) `diff -u` of before.txt (C5, 90746a8) vs (b)'s new output, each line explained by a named commit. **STOP and send back to R3, with no build commit**, if (b) has a changed line naming any item other than 142, or (c) shows a status change for an item that reads complete, LEGACY or STUCK in before.txt with no commit to that item since 90746a8, or (a) has a restored or newly hidden row in a file and label a reader reads (03 step 6 list), apart from the first-line-only exception. Full clone (RI-014); bytecode guard on every run (RI-015). R3's prediction stands: (b) is empty. C1 only turns comments into text, never the reverse, so it cannot add hidden rows.

T7, mutants: `scripts/mutants.py --ref <build sha>` only. Call A rows (check_pipeline.py): `--paths tests/test_pipeline_check.py tests/test_md_comments.py -k md_lines`. Call B rows (tests/test_md_comments.py): `--paths tests/test_md_comments.py`. Each row's first cell is the conjunct key or the hand id below. Equivalences are column-0 `equivalent: <key> <reason>` lines in the same run section.

T8, probe P (03 step 8): the 8c9d8b3 copy in place of logs/recurring-issues.md; `test_closer_dropped_from_head_copy_hides_headings` fails with `logs/recurring-issues.md: no line equal to the closer`, not ValueError. Scratch worktree only.

T9: full suite (no new failure against the base run), `test_every_py_compiles_on_oldest_python` (walrus and f-strings are 3.8+, RI-008), and the check_pipeline line.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Notation (no literal delimiters) | This file's Notation; C2 escaped constants; C6 duty for 05/06 |
| Decision 1, F1 "reconstructed (138/06 L190)" | T1 F1 id; Files 3 |
| Decision 2 R-a one row per line | `_md_lines` row emission; F11, F39, T3a |
| Decision 2 R-b fences first | `_md_lines` fence branches + `_fence_open`; F6, F24, F25, F29, F30, F34, F35 |
| Decision 2 R-c block comment (p+2, later line, backticks ignored, to end) | `_md_lines` `m` branch; F7, F8, F9, F11, F12, F18, F19 |
| Decision 2 R-d rest of line read again | `_md_inline(lines, j, c + 3, ...)` and `end[1] + 3`; F7, F8, F10 |
| Decision 2 R-e inline (equal-length spans, +4, later line, first wins) | `_md_inline`; F1-F4, F10, F16, F27, F31-F33 |
| Decision 2 R-f paragraph ends (blank, fence, line-start O, ATX) | `_para_end`; F5, F13, F14, F17, F21-F23 |
| Decision 2 R-g inside lines empty rows | `[("", "out")] * (...)`; F2, F9, F11 |
| Decision 2 G1-G7 | docstring; F16, F15, F38, F37, F36, F7, F39 (G3-G6 are pinned too, beyond 03) |
| Decision 2 "I1 copies them into the docstring" | Files 1 docstring list |
| Decision 3 precedence (cmark-gfm/pandoc optional) | 05 pastes a run or writes "not measured" |
| Decision 4 effect gate and stop rule | T6 (copied whole) |
| Decision 5 no template edit | Files: none (only C6 as a duty in this plan) |
| Decision 6 floors work >= 1129, audit >= 120, openers >= 20, old >= 11 | T4; Files 4 (test_scope_pins, test_repo_markdown_comments_closed) |
| Decision 7 OQ7 | DROPPED: settled in 03 (8502aef); nothing to build |
| Step 1 tests first, red run | T1 (27 red / 13 green, superseding 03's 15/2 for F1-F17, which still holds within it) |
| Step 2 replace `re.sub`, docstring, callers unchanged | Files 1, 2; T2 |
| Step 3 (a) line numbers, (b) agreement with G7 exclusion | Files 4; T3 |
| Step 4 scope widened, missing dir message, pins, `_scope_tree` 4 to 6, Known gap sentence | Files 4; T4 |
| Step 5 extras (r6, r3, r2, x4, ValueError) | Files 4; T5; hand rows M17-M20 |
| Step 6 effect gate (a)(b)(c) | T6 |
| Step 7 mutants (20 rows) | T7 and the key table; 03 M-rows mapped below (C4) |
| Step 8 probe P | T8 |
| Step 9 suite, 3.10 compile, done line | T9 |
| Missing inputs rows 1-9 | Guardrail tests, Missing inputs |
| Prevention guardrail (1)-(5) | (1) Files 1 + T1; (2) T3; (3) T4; (4) T5; (5) T7 |
| Table B M1 old body | DROPPED as a row: T1's base run is that check (27 fail) |
| M2 span check off | `_md_inline/opnd` drop of `t.start() < k`, `or` swap (F1) |
| M3 parity, not equal length | `cmp len(u[0]) == len(t[0])` ne/le/ge (F3, F31, F32) |
| M4 / M5 / M6 / M14 paragraph ends | `_para_end/opnd` x4 (F5, F13, F14, F17) |
| M7 comment rows dropped | hand H7 (F11, T3a) |
| M8 block closer p+4 | hand H1 (F12) |
| M9 unclosed block read as text | `_md_lines/cmp x is None:is-not` (F9, F11) |
| M10 comment check before fence check | hand H10 (F6) |
| M11 spans read inside a block | hand H11 (F8) |
| M12 reading stops after the first span | hand H12 (F10) |
| M13 no rescan after a closer | hand H13 (F10) |
| M15 / M16 work and audit globs | hand M15, M15b, M16 (pins) |
| M17-M20 | hand M17-M20 (T5) |

## Guardrail tests
- Feasibility: scope floors (C1 1129 / 120, C2 20 openers, 2026-12-09 08:34 UTC) → `test_scope_pins`, `test_repo_markdown_comments_closed`. The G7 exclusion bound (9 files, Grep 2026-12-09) → `test_md_lines_agrees_with_comment_scan` asserts and prints. Paragraph-end window rule (R-f; 03 C3: 34 of 106 rows over 30 files hide 211 lines) → F5, F13, F14, F17, F21-F23 + T6(a) measured rows diff.
- Missing inputs: scope dir missing → `MISSING[missing_dir]`; work/audit empty → `MISSING[empty_work]`, `MISSING[empty_audit]`; recurring-issues.md missing → `MISSING[no_ri_file]` (exists); unreadable md → `MISSING[unreadable]` (exists); fixture missing → `MISSING[fixture_missing]` (exists); splitlines-only chars → 3b assert; base `git show` fails, before.txt gone, shallow clone, no pandoc → T6/05 procedure lines (`not computed (<git error>)`, `not available (before.txt missing)`, `git fetch --unshallow` stated, `not measured`), never "no change"; Python 3.10 absent → T9 compile test.
- Compound checks: I2 pastes, whole and fenced, the output of `python3 scripts/conjuncts.py <file> <function>` and the same with `--check 05` for: scripts/check_pipeline.py::_fence_open, ::_para_end, ::_md_inline, ::_md_lines (whole functions, no --lines; all lines new or moved) and tests/test_md_comments.py::scope_files. One mutant row per printed key, each with its killing fixture, or a column-0 `equivalent: <key> <reason>`. NOT LISTED kinds with n > 0: binop → hand rows H1-H9; int-constant → covered by the same hand rows (each changes the constant inside its binop), the rest "none: loop bounds and slice ends, any change of which is an H-row or the RuntimeError bound"; subscript, other-call, augassign → "none: indexing, helper calls and `j += 1`/`rows +=` counters; a dropped counter loops (ERROR, never scored); behaviour pinned by T1 rows". I2 copies these words or replaces them with measured rows.

  Predicted keys (loc assigned by the lister; I2 maps each printed key to the line here; a printed key not in this table, or a predicted one not printed, is a 05 Deviation):

  _fence_open (12): opnd `m` drop (crash on any non-fence line, F1); opnd `not (...)` drop (F34); and swap (F34); inner opnd `m[1][0] == "`"` drop (F35); inner opnd `"`" in m[2]` drop (F6); inner and swap (F6); not drop (F6); cmp `==`:ne (F34); cmp `in`:not-in (F6); call `FENCE_OPEN.fullmatch`:to-match **E1**; :to-search (F24); `np@FENCE_OPEN.1:hand` ` {0,3}` to ` {0,2}` (F25).

  _para_end (12): opnd `not line.strip(" \t")` (F5); opnd `_fence_open(line)` (F14); opnd `BLOCK_OPEN.match(line)` (F17); opnd `ATX.match(line)` (F13); or swap (F5); not drop (F2); `BLOCK_OPEN.match`:to-fullmatch (F17), :to-search (F20); `ATX.match`:to-fullmatch (F13), :to-search (F20); `np@BLOCK_OPEN.1:hand` `{0,3}` to `{0,2}` (F18); `np@ATX.1:hand` `{0,3}` to `{0,4}` (F23).

  _md_lines (18): cmp `j < len(lines)`:le (IndexError, F1), :ge (no rows, F1); cmp `char is not None` (first):is (crash in re.escape, F1); call `re.fullmatch`:to-match (F29), :to-search (F29); `np@+N.1:hand` (f-string closer) `{{{n},}}` to `{{3,}}` (F30); call `BLOCK_OPEN.match`:to-fullmatch (F9), :to-search (F13); `np@BLOCK_OPEN.1:hand` `{0,2}` (F18); cmp `fence is not None`:is (crash, F1); cmp `m is None`:is-not (crash, F1); cmp `c != -1`:eq (F12), :lt (F12), :gt **E2**; cmp `MD_CLOSE in lines[x]`:not-in (F11); cmp `x is None`:is-not (F11); cmp `end is not None`:is (F2); cmp `char is not None` (return):is (F1 open flag).

  _md_inline (39): cmp `t is not None`:is (crash, F1); opnd `t is not None` (crash, F1); opnd `(k == -1 or ...)` (F16); and swap (crash, F1); opnd `k == -1` **E4**; opnd `t.start() < k` (F1); or swap (F1); cmp `k == -1` (span test):ne (F16), :le **E3**, :ge (F16); cmp `t.start() < k`:le **E5**, :ge (F1, F16); cmp `len(u[0]) == len(t[0])`:ne (F3), :le (F31), :ge (F32); cmp `close is None`:is-not (F1); cmp `elif k == -1`:ne (RuntimeError, F1), :le **E6**, :ge (F10); cmp `(c := ...) != -1`:eq (F10), :lt (F10), :gt **E7**; call `ATX.match(s)`:to-fullmatch (F26), :to-search (F28); opnd `_para_end(lines[x])` (F5); opnd `MD_CLOSE in lines[x]` (F2); or swap (F2); cmp `MD_CLOSE in lines[x]`:not-in (F2); opnd `x is not None` (crash, F33); opnd `not _para_end(lines[x])` (F5); and swap (F33 crash, F5); cmp `x is not None`:is (F2); not drop (F2); call `TICKS.search`:to-fullmatch (F1), :to-match (F1); `re@TICKS.1:drop`, `:star`, `:opt` (empty match, no progress, RuntimeError on any non-empty row, F1); `np@ATX.1:hand` `{0,4}` (F23).

  tests/test_md_comments.py::scope_files (2): `test` negate on `ri.is_file()` (test_repo_markdown_comments_closed, MISSING[no_ri_file]); `not` drop on `not found` (test_repo_markdown_comments_closed).

  Equivalences (input-complete reasons, for the 05 `equivalent:` lines): E1, FENCE_OPEN ends `(.*)` with no re.S, `.` matches all but `\n`, and a `str.splitlines()` row never holds `\n`, so match reaches the end exactly when fullmatch does. E2, E7, `str.find` returns -1 or an index >= 0, so `> -1` equals `!= -1`. E3, E6, likewise `k <= -1` equals `k == -1`. E4: when `k == -1` (no O at or after i), the original appends each span verbatim and then `s[i:]`, and the mutant returns `kept + s[i:]` at once: same row, same `None`. E5: `s[t.start()]` is a backtick and `s[k]` is `<`, so they are never equal and `<=` equals `<`.

  Hand rows (call A unless marked B): H1 `p + 2` to `p + 4` (F12); H2 `k + 4` in `s.find(MD_CLOSE, k + 4)` to `k + 2` (F27); H3a `c + 3` in the block call to `c + 2` (F12); H3b `end[1] + 3` to `end[1] + 2` (F7); H4 `m.end() - 4` to `m.end() - 3` (F18); H5 `c + 3` in `_md_inline` to `c + 2` (F10); H6 `len(lines) - j - 1` to `len(lines) - j` (F9); H7 `end[0] - j - 1` to `end[0] - j` (F11, T3a); H8 `_md_lines` `range(j + 1,` to `range(j + 2,` (F8); H9 `_md_inline` `range(j + 1,` to `range(j + 2,` (F20); H10 `if char is not None:` to `if char is not None and not BLOCK_OPEN.match(line):` (F6); H11 `if MD_CLOSE in lines[x])` in `_md_lines` to `if MD_CLOSE in lines[x] and "`" not in lines[x])` (F8); H12 the span-branch assignment to `return kept + s[i:], None` (F10); H13 `kept, i = kept + s[i:k], c + 3` to `return kept + s[i:k], None` (F10); B: M15 drop `("work", "*/*.md")` (test_scope_pins), M15b `"*/*.md"` to `"*.md"` (test_repo_markdown_comments_closed), M16 drop `("logs/audit", "*.md")` (test_scope_pins), M17 `p.relative_to(root).as_posix()` to `p.name` (test_scan_paths_names_relative_path), M18 reopen `openers + 1` to `openers` (test_reopen_counts_two_openers), M19 reopen `k + 2` to `k + 4` (test_scan_fixture[reopen_short]), M20 `if not found:` to `if not found and (root / d).is_dir():` (MISSING[missing_dir]).
- Info rows: probe P's message → T8 / 03 step 8 text; C2 `20 openers` → the `>= 20` pin; 03 F14 (precedence, GFM 0.29 mirror) → F1, F16. A measured result that contradicts 03's text (a fixture row, the 27/13 count, a printed count) is a Deviation that goes back to R3.
- Guard flags: none (no guard-flag tuple is added or changed).
- Mutant ids: listed above by key and hand id only; I2/I3 copy the counts from each runner's ROWS line, never a typed total.

## Expected result
- Base run: `test_md_lines_comment_rules` 27 failed, 13 passed; `test_md_lines_readers_on_f1_f11` and `test_md_lines_keeps_line_numbers` fail. After the build, all pass. 3b passes with at most 9 printed exclusions.
- tests/test_md_comments.py at the build: 0 messages over old + new scope; the new part prints at least 1249 files and 20 openers; pins hold; T5 passes.
- Effect gate: (b) empty diff (R3's prediction, unchanged by C1); any other result follows the stop rule.
- Mutants: every listed key and hand row KILLED except E1-E7, each with its `equivalent:` line; `conjuncts.py --check 05` exit 0 for all five functions; ROWS lines pasted.
- Suite: no new failure against the base run; RI-008 compile test passes.
- Done (request): F1 gives verdict and suite (138 shape); the md-comment test passes on all of work/ and logs/audit/.

## Recurring issues checked
Read logs/recurring-issues.md first (all 201 lines). Open or ESCALATED entries checked against this plan:
- RI-001 (ESCALATED): every scope or window rule carries a dated count from 03/C1-C3 and a pinning test (Feasibility line). The new ATX rule (C1) is pinned by fixtures for each boundary (F21-F23, F26, F28). The real-tree effect is measured (T6a), not assumed.
- RI-014 (OPEN): T6 runs in a full clone, and a shallow clone is a named missing input.
- RI-016 (OPEN): mutants only through scripts/mutants.py at the build sha, in two calls with fixed selections. A looping mutant would give ERROR, not KILLED, so C2 bounds the loop.
- RI-017 (OPEN, this item): this file holds no literal delimiter. C6 sets the same duty for 05/06, because after 142 the reader hides inline comments like GitHub.
- Also applied: RI-002 (no absent input becomes a pass: Missing inputs line; an unclosed inline O is text, not a comment, and an unclosed block hides to the end, both pinned); RI-004/005 (each fixture traced by hand against R-a to R-g and C1; red/green re-derived 27 + 13 = 40); RI-006 (no typed mutant total); RI-008 (3.10 syntax: walrus, f-strings; compile test); RI-012 (negatives beside positives: F19, F23, F24, F28, F33, F37, F40); RI-013 (T6 whole-output diffs); RI-015 (bytecode guard on every manual run in T6 and T8).

Scratch dir: /tmp/scratch/i1-142-r1-cfq5kmzy (made by the orchestrator, 2026-12-09 08:53 UTC; not used: I1 has no shell).

Log fields: FIT WITH CHANGES | 3 files planned
