# 04 Build plan - 133
Fit verdict: FIT WITH CHANGES

Input: work/133/03-handoff.md (Status: READY; check_handoff PASS, 48 rows -> 41 / 6 / 1). Branch daily-fixes/2026-11-30 (a RULES BRANCH; .claude/agents/i1-reviewer.md re-read on this checkout, including the item 118 "0 files planned" sentence).

Fit check:
- ~$3k account / strategy rules: not touched. This is a pipeline tool (scripts/conjuncts.py) and its tests. No ccbot/, config/, broker, order or 001 rule change, and no RULE_PATHS file (templates/, .claude/, check_pipeline.py, check_handoff.py) is edited, so the person's OK is not needed to build it.
- Existing code: the plan reuses `check_pipeline.RUN_HEADING` (L568), `_section_flags` (L1762) and `_md_lines` (L743) as they are, read from the module, not copied. I checked each one at this checkout: `_section_flags(rows, heading)` uses `re.match(heading, line)` on "out" rows, so the opener and its `#{1,2} ` close behave as 03 step 4 says, and it tests the opener before the close. Only two files use `conjuncts.py`: tests/test_conjuncts.py, plus the pinned S_I2/S_I3 sentences in i2/i3, which are unchanged. The --check fixture tests/conjuncts_fixture_122_05.md has no run heading, so it is read whole and test_replay_rb keeps its result.
- Conflicts: none found. The template's `Mutant rows:` field sits inside `## Test output` (templates/build-report.md L9-L15) and inside `## Tests re-run (output)` (templates/verification.md L8-L13), which is where b1 reads.

Changes to 03 (why the verdict is WITH CHANGES):
- C1 (missing pin; RI-002 shape): 03 step 5 has no pin for "the last run section holds no rows at all". A plausible fail-open edit, "if the last section has no key row, fall back to the whole md", survives every 03 pin: (i) has 44 rows in its last section, so the fallback does not fire there. Add pin (viii), below.
- C2 (absent-case pin made explicit): 03 lettered its pins (i)-(v) and (vii), so there is no (vi). The "no run heading -> whole md" rule (03 Missing inputs row 1) is covered today only by existing tests whose mds have no `## ` heading at all. Add pin (vi): a headless md with a `## Deviations from plan` heading and the row under it still covers. This kills "close at `## ` even when there is no opener" and "no opener -> read nothing".
- C3 (agent-visible rule, 1a last clause): b1 changes where I2/I3 must put rows and `equivalent:` lines. They must now be in the latest run section of each md, every round. No agent or template text says where `equivalent:` lines go (Grep `equivalent` in .claude/: 0 hits; templates: only the Compound checks line, which names no place). This item does not change that text, because b2 was rejected and the Compound checks line is pinned word for word by `test_rule_text_pins`. Two things are planned instead: (a) the conjuncts.py docstring rule h states the placement rule, and (b) **the orchestrator opens a follow-up request** (RULE_PATHS, needs the person's OK) to add one clause to templates/build-report.md and templates/verification.md beside `Mutant rows:`: "each round's run section repeats the full mutant table and any `equivalent:` lines; --check reads only the latest run section (item 133)". The failure mode until then is closed: a stale placement gives `MISSING`, exit 1, never a pass. Measured impact on the last real case: 125/06 put its 4 `equivalent:` lines only in round 1 (L2653-L2656), but each of those 4 keys also has a row in round 3 (L5474, L5492, L5496, L5497). Rows cover whatever the outcome (Known gap), so 125/06 would not have lost coverage under b1.

## Extra research (with sources)
1. Parenthesised-expression positions (affects step 2's `y := a.next` segment and RI-008 / 3.10). bpo-39474, "col_offset for parenthesized expressions looks weird" (https://bugs.python.org/issue39474), reported that node positions dropped the opening parenthesis in shapes like `(2+2).source`. It was fixed by Serhiy Storchaka's patch "Fix AST pos for expressions like (a)(b), (a)[b] and (a).b", merged 2020-02-12 and backported to 3.8. Consequence: from 3.9 on, and so on the project's 3.10 floor, positions of a parenthesised operand follow the expression without its parens. That matches 03's measured `test@+1.1:negate y := a.next` (01 F11, 3.11/3.13). This lowers the 3.10 risk but does not measure it, so 05 still says "3.10 not run" (03 Missing inputs). Related background, same subject: https://github.com/python/cpython/issues/77701 (bpo-33520, ast.Tuple col_offset).
2. Simpler method for step 4: no new regex is needed. The opener is the alternation of the two RUN_HEADING values, each wrapped in `(?:...)`, and `re.match` anchors both branches at column 0. `_section_flags` already gives the inside/outside flag per row, so "rows of the last section" is `i > last_opener_index and flags[i]`. Since nothing after the last opener can reopen, this is exactly the span from the last opener to the next `# `/`## ` row. This replaces any hand-written section walker (fewer keys to mutate).
3. Edge R3 did not pin, now planned: HTML comments. `_md_lines` drops closed `<!-- ... -->` before line states, so a run heading inside a closed comment is not an opener. An unclosed `<!--` stays as text (RI-017 shape), and a heading after it would still open. Fail-safe in both directions, since rows behave the same. No new pin; listed so I2 does not invent a comment rule.

## Files to create/change
1. scripts/conjuncts.py
   - New helper `_last_run_rows(cp, rows)` -> list of (line, state). Docstring: "Rule h (item 133): the rows of the last run section of one md, or all rows when the md has no opener." Body, as planned:
     - `opener = "|".join(f"(?:{h})" for h in cp.RUN_HEADING.values())`
     - `starts = [i for i, (line, state) in enumerate(rows) if state == "out" and re.match(opener, line)]`
     - `if not starts: return rows`
     - `flags = cp._section_flags(rows, opener)`
     - `return [r for i, (r, inside) in enumerate(zip(rows, flags)) if i > starts[-1] and inside]`
   - `coverage`: iterate `_last_run_rows(cp, cp._md_lines(text)[0])` instead of `cp._md_lines(text)[0]`. Nothing else changes: the "out" filter, EQUIV_RE, the L431 split, KEY_RE, the prefix check, and the covered/unknown handling stay as they are, pooled across mds. There is no fallback to the whole md when the last section has no rows (C1).
   - Module docstring rule h is rewritten to say: per md, if any column-0 "out" line matches a check_pipeline RUN_HEADING value (`## Test output`, `## Tests re-run`), only the rows after the last such opener, up to the next `# `/`## ` "out" line, are read (`### ` does not close). Rows and `equivalent:` lines elsewhere in that md neither cover nor count as UNKNOWN, so each round's run section must repeat the full mutant table and any `equivalent:` lines. A row is an "out" line starting with `|`, with or without a space after it. Known gaps adds: "an md with no run heading is read whole, so a non-template md is not round-scoped". The c7 text is unchanged (03 01-A7: it already says the window is on the test node and lists the keyed types).
2. tests/test_conjuncts.py: the new tests below. No existing test changes.

The 05/06 files are I2/I3 outputs and are not counted as planned files.

## Tests and checks
New tests (whole expected output each; `gone = P1_KEYS[5]` = `fx/cmp@+1.2:gt`; P1 has 45 keys):
- `test_a1_window_on_multiline_test_node[3-3, 7-7, 2-2, 6-6]` (03 step 1; kills i3x1). Source: `def h(a):\n    if (\n        a\n    ):\n        pass\n    while (\n        a\n    ):\n        pass\n`. Expected:
  - 3-3 -> `(0, ["h/test@+2.1:negate a", *ZEROS, "CONJUNCTS 1"])`
  - 7-7 -> `(0, ["h/test@+6.1:negate a", *ZEROS, "CONJUNCTS 1"])`
  - 2-2 -> `(2, ["ERROR empty window: lines 2-2 in h"])`
  - 6-6 -> `(2, ["ERROR empty window: lines 6-6 in h"])`

  I re-derived these from L145/L204/L454-L456: the test `a` is at L3 and L7; If is at L2 and While at L6.
- `test_a2_bare_namedexpr_constant_binop_tests` (03 step 2; kills i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr). Expected output exactly as 03 step 2: 3 test keys at +1, +3, +5; binop 1; int-constant 1; CONJUNCTS 3. I re-derived it: `True` is a bool, so int-constant counts only `1`; NamedExpr, Name and Attribute are not counted.
- `test_k24_no_space_row_covers` (03 step 3; kills a1-pipe-space): `_table(P1_KEYS minus gone) + f"|{gone}|KILLED|\n"` -> `(0, [*P1, _check_line(45, 0, 0)])`. Put the comment `# kills a1-pipe-space` after the colon, not in the name.
- `test_b1_round_scope[...]`: one parametrized test, or separate named tests (I2's choice). Every id gives the whole expected tuple:
  - (i) `## Test output (pasted, not summarized)` + `_table(P1_KEYS, ["fx/cmp@+99.1:gt"])`, then `## Test output (round 2, pasted)` + `_table(P1_KEYS minus gone)` -> `(1, [*P1, "MISSING fx/cmp@+1.2:gt", _check_line(45, 1, 0)])`.
  - (i-06) The same as (i) with `## Tests re-run (output)` / `## Tests re-run (round 2)`.
  - (ii) `## Tests re-run (output)` (empty), then `## Tests re-run (round 2)` + `_table(P1_KEYS[:20])` + `### more` + `_table(P1_KEYS[20:])` -> `(0, [*P1, _check_line(45, 0, 0)])`.
  - (iii) Round 1 section: `_table(P1_KEYS minus gone)` + `equivalent: {gone} r`. Last section: `_table(P1_KEYS minus gone)` -> MISSING gone, `_check_line(45, 1, 0)`, exit 1.
  - (iii-b) The same `equivalent:` line inside the last section -> `(0, [*P1, _check_line(45, 0, 0)])`.
  - (iv) Last section `_table(P1_KEYS minus gone)`, then `## Deviations from plan` + `| {gone} | KILLED |` -> MISSING gone, exit 1.
  - (v-fence) `## Test output (x)` + full table, then a ``` fence holding `## Test output (round 9)`, then the fence close -> `(0, ..., _check_line(45, 0, 0))`.
  - (v-indent) The same with `  ## Test output (round 9)` (two leading spaces, out of fence) -> `(0, ...)`.
  - (vi) (C2, absent opener) No run heading: `_table(P1_KEYS minus gone)` + `## Deviations from plan` + `| {gone} | KILLED |` -> `(0, [*P1, _check_line(45, 0, 0)])`.
  - (vii) Last section with `| {gone} | SURVIVED |` in place of KILLED, all other rows present -> `(0, ...)` (Known gap: outcome not read).
  - (viii) (C1, empty last section) `## Test output (pasted)` + `_table(P1_KEYS)`, then `## Test output (round 2, pasted)` + one prose line and no table -> exit 1, `[*P1, *[f"MISSING {k}" for k in P1_KEYS], _check_line(45, 45, 0)]`.

Proof that the pins bind (I2 shows it on the pre-build code at the parent sha, pasted whole): (i), (i-06) and (iii) fail on today's pooled `coverage`. (i) and (i-06) give `UNKNOWN fx/cmp@+99.1:gt` with `_check_line(45, 0, 1)`, and (iii) gives exit 0. (viii) fails on today's code too (exit 0, 45 of 45).

Measurements, pasted whole in 05:
- (a) `python3 scripts/conjuncts.py scripts/conjuncts.py coverage --check work/133/05-build-report.md`, exit 0. Then the same for `_last_run_rows` (S-I2).
- (b) The 03 step 7(b) feasibility probe on 125's data. Copy 125's conjuncts.py into the scratch dir with `git show 78ee5ad:scripts/conjuncts.py`, then run the BUILT scripts/conjuncts.py with `<scratch>/c125.py coverage --check work/125/05-build-report.md`. Expected: `CONJUNCTS 78` and `CHECK 78 of 78 listed covered, 0 missing, 0 unknown`, exit 0. If 78ee5ad is not the 125 build sha, I2 names the sha used and why (Deviation).
- (c) Info only: the same as (b) with `--check work/125/06-verification.md`. Expected 78 of 78, by reading: round 3 rows L5474-L5497 include the 4 keys whose `equivalent:` lines are in round 1 only (C3). Any other result is pasted and stands.

Full suite: `python3 -m pytest -q` with the env line (PYTHONDONTWRITEBYTECODE=1 and a fresh PYTHONPYCACHEPREFIX). Paste the summary as printed. Then `python3.11 -m py_compile scripts/conjuncts.py tests/test_conjuncts.py` where available (RI-008).

`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <literal path or directory>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines as k (one base: k is that base's count; two or more: k is the count from HEAD to a clean `git merge-tree` result, which can be 0 while one base has a hit, otherwise the largest base count); a `not computed` line with no k means keep the old code, and a `<ref>: k = ...` line whose confirm is `not computed (...)` counts with that k; never compare a branch's text with HEAD's (items 117, 121).
(No cross-branch "adds X" claim is made in this plan, so `--added` is not needed.)

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Step 1: multi-line test window, 4 ids (counts 1, 1, 0, 0) | Tests: `test_a1_window_on_multiline_test_node[3-3, 7-7, 2-2, 6-6]` |
| Step 2: NamedExpr / Constant / BinOp bare tests | Tests: `test_a2_bare_namedexpr_constant_binop_tests` |
| Step 3: `\|key\|` no-space row + docstring clause | Tests: `test_k24_no_space_row_covers`; Files 1, docstring rule h |
| Step 4: b1 last-run-section read, opener from RUN_HEADING, close via `_section_flags`, headless read whole, docstring + Known gaps | Files 1: `_last_run_rows`, `coverage` change, docstring rule h and Known gaps |
| Step 5: pins (i), (i-06), (ii), (iii), (iii-b), (iv), (v), (vii) | Tests: `test_b1_round_scope` ids (i) to (v-indent), (vii); plus C1 (viii) and C2 (vi) |
| Step 6: 05 mutant run via scripts/mutants.py (6 targets, b1 mutants, Compound checks rows) | Guardrail tests: Compound checks and Mutant ids |
| Step 7(a): dogfood `--check` on 133/05 | Tests and checks: Measurements (a) |
| Step 7(b): 125/05 probe, 78 of 78 | Tests and checks: Measurements (b); Guardrail tests: Info rows |
| Step 8: i3x6 stays open; no "c7 fully pinned" claim; no ccbot/config/broker change | Expected result (last two bullets) |
| Decision: b1 adopted, b2 not; AGAINST 1 (full table each round) accepted | Files 1 docstring; C3 follow-up request for the template text (orchestrator opens; RULE_PATHS) |
| Decision: headless md = one section, read whole | Files 1 Known gaps; Tests (vi) (C2) |
| Decision: `equivalent:` lines round-scoped | Tests (iii), (iii-b) |
| Decision: (a) both statement kinds and both edges; (c) pin adopted, docstring keeps `\|` | Tests a1 (4 ids), k24 |
| Missing inputs: run heading absent | Tests (vi), plus the existing headless k1-k23 and r-b, unchanged |
| Missing inputs: no rows in the last section -> MISSING | Tests (viii) (C1); (i) for a single missing key |
| Missing inputs: unreadable md | Existing `test_k9_md_not_utf8`, `test_e8_missing_md`, unchanged |
| Missing inputs: `--lines` window with no key | Tests a1 [2-2], [6-6] |
| Missing inputs: no source segment | Existing `test_e6_no_source_segment`, unchanged |
| Missing inputs: python3.10 positions | DROPPED: not measurable here (3.10 not installed, RI-008); 05 states "3.10 not run"; Extra research 1 gives the upstream fix that bears on it |
| Missing inputs: i3x1 exact text not quoted | Covered by both edges and both kinds (a1, 4 ids) |
| Request "Done looks like": stale row no longer covers a new key | Tests (i), (i-06) |
| 1a: code changes a rule people follow | No 001 rule changed. The agent-placement rule changes (C3): docstring now; follow-up request for the template text |

## Guardrail tests
- Feasibility: step 1 window counts 1/1/0/0 -> `test_a1_window_on_multiline_test_node` (4 ids). Step 4 "last section only": 78 of 78 on 125/05 (03, by reading) -> Measurements (b), with the printed CHECK line standing. Step 4 headless reach is 0 of 80 step files (091-130), pinned as a rule by (vi). Marker placement: 2/2, 3/3 and 2/2 in 123/124/130 06. That is information only, since check_pipeline's `mutant_rows_problems` is not changed.
- Missing inputs: run heading absent -> (vi). Last section empty -> (viii). Unreadable md -> k9/e8 (unchanged). Empty window -> a1[2-2]/[6-6]. No segment -> e6 (unchanged).
- Compound checks: scripts/conjuncts.py::coverage -> I2 pastes, whole and fenced, the output of python3 scripts/conjuncts.py scripts/conjuncts.py coverage and of the same command with --check work/133/05-build-report.md; one mutant row per printed key (first cell = the key), each with the fixture it fails (assert or crash), or a column-0 equivalent: <key> <reason>; each NOT LISTED kind with n > 0 gets hand rows or "none: <reason>" (items 114, 125)
- Compound checks: scripts/conjuncts.py::_last_run_rows -> the same duty for `_last_run_rows`, with the keys the lister prints taken as authoritative. By reading, they should include:
  - `not` on `if not starts`: a UnaryOp Not test is keyed, so it gets no `test` key.
  - The `and` in `state == "out" and re.match(...)`, with its operands and the `==` cmp.
  - The `and` in `i > starts[-1] and inside`, with its operands and the `>` cmp.

  NOT LISTED kinds with n > 0 get hand rows: subscript `starts[-1]` -> `[0]` (killed by (i) and (iii)); int-constant (the `1` in `-1`) -> `[-2]` (killed by (i)).
- Info rows: Measurements (b) -> 03 rows 01 B6 / 02 FOR 1 ("78 of 78 by reading"). Measurements (c) -> C3 (125/06 not harmed). A printed result that contradicts 03's 78 of 78 is a Deviation that sends 03 back to R3 (item 119).
- Guard flags: none (no tuple of override flags added or changed).
- Mutant ids (hand rows, beyond the lister rows): i3x1, i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr, a1-pipe-space; b1-read-all-sections, b1-first-not-last, b1-only-05-opener, b1-only-06-opener, b1-equivalent-file-wide, b1-no-close-at-h2, b1-ignore-fence-state, b1-fallback-whole-when-last-empty (C1), b1-headless-reads-nothing (C2), b1-close-even-without-opener (C2). The count comes from the runner's ROWS line only (item 122). The runner is scripts/mutants.py, with FILE sha256, CLEAN, BASE exit 0 and the same ids (RI-016). Paste the env line (RI-015).

## Expected result
- New tests pass on the build: a1 x4, a2, k24, b1 ids (i), (i-06), (ii), (iii), (iii-b), (iv), (v-fence), (v-indent), (vi), (vii), (viii). Every existing test in tests/test_conjuncts.py passes unchanged, and the full suite is green.
- (i), (i-06), (iii) and (viii) fail on the parent sha (pasted).
- i3x1, i3x7, i3x8, i3x9, a1r3-i3x7-namedexpr and a1-pipe-space are KILLED by a named test (request "Done looks like"). Every b1 hand mutant is KILLED.
- Measurements: (a) exit 0 for both targets; (b) CHECK 78 of 78, exit 0, or a Deviation; (c) printed as info.
- 05 says: i3x6 stays open (I3 judged it equivalent, 125/06 L5443); "c7 fully pinned" is not claimed; 3.10 not run; no ccbot/, config/, broker or order change.
- Follow-up for the orchestrator (C3): open a request to add the "each round's run section repeats the full mutant table and any `equivalent:` lines" clause to templates/build-report.md and templates/verification.md (RULE_PATHS, the person's OK).

Recurring issues checked (logs/recurring-issues.md read first; each open or ESCALATED entry checked against this plan):
- RI-001 (ESCALATED): every window/filter rule has a computed dated count in 03 and a pin here. Step 1: 1/1/0/0, pinned by a1. Step 4: 78 of 78 (Measurements b) and 0 of 80 headless (pinned as rule (vi)). The empty case is named (`MISSING`, `ERROR empty window`) and pinned by (viii) and a1[2-2]/[6-6]. Held.
- RI-014 (OPEN): no git call added to conjuncts.py. Only Measurements (b) uses `git show`, and that is an I2 measurement. Not touched.
- RI-016 (OPEN): mutants run only through scripts/mutants.py with sha256/CLEAN/BASE exit 0/same ids (Mutant ids line). Held.
- RI-017 (OPEN): the change reads md through `_md_lines`, which drops only closed comments. An unclosed `<!--` (the RI-017 shape) leaves the text visible and fails safe (Extra research 3). No new structure risk. Not touched otherwise.
- GUARDED entries this item touches:
  - RI-002: no silent fallback. C1 forbids the whole-md fallback and pins it (viii). Headless is a stated rule (vi).
  - RI-004/RI-005: the a1/a2/k24/(i)/(viii) numbers were re-derived from L145/L204/L221-L226/L431 and `_check_line`.
  - RI-006: no typed mutant total.
  - RI-008: 3.10 not run, stated; py_compile on 3.11.
  - RI-010: b1 is a check. Its agent-facing clause goes to a follow-up request (C3), not into silent text.
  - RI-012: the opener uses `re.match` at column 0; fence/indent pins (v).
  - RI-015: env line.
- RI-003, RI-007, RI-009, RI-011, RI-013: not touched by this change.

Log fields: FIT WITH CHANGES | 2 files planned
