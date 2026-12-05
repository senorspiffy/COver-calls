# 04 Build plan - 118
Fit verdict: FIT WITH CHANGES

Fit check: this is test and agent-text tooling only. It has no strategy, order, broker, ticker or cash effect on the ~$3k account, and no screen (step 3a n/a). Nothing changes in scripts/, ccbot/, config/ or templates/. 118 builds last, on HEAD c863bf0 (114, 116, 117 in) plus 115 (tests/test_agent_tools.py only, so no file overlap). The changes are 03's design with six I1 changes:
- **C1 (bug in 03 step 1/2).** 03's S7_GUARD text ends `(item 112 04 R2-1, item 118)`. The substring `(item 118)` is not in it, so step 2's `"(item 118)" in S7_GUARD` would fail on the real code. The fixed text is in Files 1.
- **C2 (missing boundary, step 4).** `len(found) != 1` has two directions. 03 tests only 2 found. I add a `0-equivalent` case, so `!= 1` → `> 1` (M3b) is killed.
- **C3 (compound check, step 4).** `(site, col) != (EQUIV_SITE, 4)` has two conjuncts. 03's `other-site` case changes only the site, so `site != EQUIV_SITE` alone survives. I add an `other-column` case and split M4 into M4a and M4b (item 114).
- **C4 (missing mutants).** Per the item 114 Compound checks line: M2b (`> 2`), M9 (`col >= 4`), M10 (startswith dropped), M8b (I1 format), and one text-deletion mutant per text-pin conjunct.
- **C5 (fail locally, not at import).** OTHER and EQ are computed inside the step 4 test body, not at module level. If SITE_ROWS has no OTHER row, only that test fails (IndexError). A module-level `[...][0]` would stop collection of the whole file.
- **C6 (03 Scope note).** 03 says "`RULES BRANCH:` will name the branch". That is wrong for this checkout (templates/build-plan.md line 6, item 113): RULES BRANCH lists only remote branches not merged into HEAD. The person sees the two agent-file sentences in `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py` and in the PR diff.

Recurring issues checked (item 013), against logs/recurring-issues.md read first:
- RI-001 (ESCALATED). Every count below was re-read on HEAD by I1:
  - 17 SITE_ROWS (L6154-L6198), with 1 EQUIVALENT kill among 34;
  - `>= TIMED_FROM \` at line end: 1 hit (scripts/check_pipeline.py L1094, was L1097);
  - I2 `0 files changed` lines in logs/: 1 (logs/implementation/2026-11-25.md L7, item 100);
  - I1 `| 0 files planned` lines in logs/: 0;
  - `0 files changed` in tests/: 0;
  - `0 files planned` fixtures in tests/: 4 (L3454, L4870, L4872, L4909).

  Every mutant's failing set is traced below before FIT.
- RI-014 (OPEN). No git-depth path is added. One dependency: `test_repo_pipeline_has_no_skipped_items` skips on a shallow REPO (L228-L229), so M8's second id needs a non-shallow scratch worktree (Tests 3).
- GUARDED entries also checked:
  - RI-002: the helper never defaults. Missing EQUIVALENT, pins or OTHER fail and are never skipped. A 0 count from `grep -c` is valid only with `git exit 0` (Files 2).
  - RI-004/005: the Self-check traces were re-derived for the new cases.
  - RI-006: no hand totals. Collected-id delta is computed in Expected result.
  - RI-007: Scope FULL.
  - RI-008: no nested same-quote f-strings.
  - RI-009: step 0 re-read.
  - RI-010: every new sentence has a pin and a deletion mutant.
  - RI-012: exact list compares and phrase pins only.
  - RI-015: the bytecode guard is on every mutant run.
- Not applicable: RI-003, RI-011, RI-013 (no realtest change; Real-data field "not required").

## Extra research (with sources)
- **pytest marks keep the docstring.** Step 2 reads `test_s7_from1_same_output.__doc__` through two decorators (`@NO_GIT`, `@pytest.mark.parametrize`). `MarkDecorator.__call__` runs `store_mark(unwrapped_func, self.mark)` and then `return func`. `store_mark` only sets `obj.pytestmark`, so the same function object, with its `__doc__`, comes back. [https://raw.githubusercontent.com/pytest-dev/pytest/main/src/_pytest/mark/structures.py]
- **Why C5 matters.** An error raised at module import is a collection error. pytest then does not run the file's tests, and the run does not end with exit 0 ("0: All tests were collected and passed successfully"). An IndexError inside one test body is exit 1, "some of the tests failed". So computing OTHER in the test body limits the damage to that one test. [https://docs.pytest.org/en/stable/reference/exit-codes.html]
- **Re-read on HEAD c863bf0 (03 line numbers moved +21 in tests).**
  - In tests/test_pipeline_check.py:
    - SITE_ROWS comment L6145-L6151;
    - SITE_ROWS L6154-L6198, with the EQUIVALENT row at L6167-L6172;
    - `test_from_site_census` L6220-L6240, with the 4 inline EQUIVALENT lines at L6237-L6240;
    - `_pins` L6254, `_kill_ids` L6261;
    - `_pins("EQUIVALENT: x")` L6310;
    - `S7_SITE` L6340;
    - `test_s7_from1_same_output` L6344-L6374 (docstring L6352-L6353, guard L6356, replace L6359);
    - `test_log_after_i3_fail_is_written` L3437-L3448;
    - `_request`/`_log` L747/L752, `_steps`/`_log_line`/`_written` L3398/L3403/L3410.
  - In scripts/check_pipeline.py:
    - S7 gate L1094;
    - `I2_TIMED` L493;
    - `LOG_FORMAT["I1"]` L573, `["I2"]` L574;
    - `RULE_PATHS` L546;
    - `log_fields_ok` L843-L855;
    - `_sent_back` L1246-L1266.
  - The agent files are unchanged by 114/116/117: i2-builder.md L21 (count commands) and L25 (log paragraph), i1-reviewer.md L18 (`Log fields:` sentence).
  - The i2/i1 text pins that must stay green:
    - tests L806-L810, L2438, L3889-L3896, L5218-L5221, L5648, L5654;
    - test_commit_step.py L270-L271 (POINTER count 1).

    None of them pins the sentences being added to.
  - test_agent_tools.py reads only agent frontmatter, so the body edits do not reach it.
- **The `-rs` claim.** `-rs` is the pytest option that shows skip reasons. The docstring claim "shown only under `-rs`" is sourced in 03 (F20).

## Files to create/change
1. **tests/test_pipeline_check.py**, (a) and (b), plus the (c) behaviour test:
   - (a) After `S7_SITE`, add `S7_GUARD = ("S7 site text in scripts/check_pipeline.py changed or appears more than once: every test_s7_from1_same_output row fails here by design. This is a site-text guard (item 112 04 R2-1), not a kill of S7 FROM-1 (item 118)")`. Change the guard line to `assert src.count(S7_SITE) == 1, S7_GUARD`.
   - (a) Append 03 step 1's two docstring sentences to `test_s7_from1_same_output`'s docstring, word for word: "Any edit of the live S7 line, including S7 FROM-1 itself (K7), fails every row at the S7_SITE count guard: a guard, not a kill (item 118). The test is @NO_GIT: without git it skips with reason `git not on PATH`, shown only under `-rs`, and then only test_timed_flag_ignored_below_timed_from runs as S7 FROM-1 evidence (item 118)." Keep the docstring within the file's line width by breaking lines between words, never inside a quoted phrase.
   - (a) Add one `#` comment line above `SITE_ROWS = [`: `# Item 118: why the 4-row S7 FROM-1 pin fails under any S7 edit, and what runs without git: see test_s7_from1_same_output's docstring.` This comment has no line numbers. "4-row" is the one count, and it is the param count of a test this item does not change. If I2 prefers, write "the S7 FROM-1 pin rows" instead. Either way the comment is not pinned.
   - (a) `test_s7_guard_text_written()`:
     - `doc = test_s7_from1_same_output.__doc__`;
     - `assert "not a kill" in S7_GUARD and "(item 118)" in S7_GUARD`;
     - `assert "git not on PATH" in doc and "-rs" in doc and "(item 118)" in doc`;
     - `for s in (S7_GUARD, doc): assert re.search(r"\bL\d+|:\d+", s) is None, s`.
   - (b) Add `EQUIV_SITE = "TIMED@incomplete_timed_gate"` (module level, after SITE_ROWS). Add the helper `_equivalent_problems(rows)`, pure, with no assert, near `_pins`:
     ```
     found = [(r[0], col, k) for r in rows for col, k in enumerate(r) if col >= 3 and k.startswith("EQUIVALENT")]
     if len(found) != 1:
         return [f"{len(found)} EQUIVALENT kills, need exactly 1"]
     site, col, text = found[0]
     problems = []
     if (site, col) != (EQUIV_SITE, 4):
         problems.append(f"EQUIVALENT kill at {site} column {col}, need {EQUIV_SITE} column 4")
     pins = _pins(text)
     if pins is None:
         problems.append("EQUIVALENT kill without (pinned by ...)")
     elif len(pins) != 2:
         problems.append(f"EQUIVALENT kill pins {len(pins)} ids, need 2")
     return problems
     ```
     Docstring: "Item 118: problems with SITE_ROWS' one EQUIVALENT kill (count, place, pin count); [] when none." Each mutated line text below must occur exactly once in the file.
   - (b) In `test_from_site_census`, replace the 4 lines L6237-L6240 (the exactly-one `assert [k for k in kills ...]`, `pins = _pins(SITE_ROWS[6][4])`, `assert pins and len(pins) == 2, ...`, `assert SITE_ROWS[6][0] == ...`) with `assert _equivalent_problems(SITE_ROWS) == []`. Keep `len(SITE_ROWS) == 17`, the `_from_sites` compare and the function-name loop.
   - (b) `test_from_site_census_equivalent_problems(edits, want)`, parametrized with 7 cases. In each, `edits` is a list of `(site key, column, text)`. A site key is `"EQUIV"` or `"OTHER"`. A text is a literal or the token `"EQ"`. `want` is a list of format strings using `{equiv}` and `{other}`. The body does this:
     - `other = [r[0] for r in SITE_ROWS if r[0] != EQUIV_SITE][0]`;
     - `eq = [r[4] for r in SITE_ROWS if r[0] == EQUIV_SITE][0]`;
     - it maps the keys and builds `rows = [tuple(e.get((r[0], c), k) for c, k in enumerate(r)) for r in SITE_ROWS]` from a dict `e`;
     - it asserts that every edit key exists, `set(e) <= {(r[0], c) for r in SITE_ROWS for c in (3, 4)}`, so a typo cannot make an edit a no-op (RI-002);
     - it asserts `_equivalent_problems(rows) == [w.format(equiv=EQUIV_SITE, other=other) for w in want]`, an exact list compare.

     The 7 cases (id: edits → want):

     | Case id | Edits | Want |
     |---|---|---|
     | `1-pin` | `[("EQUIV", 4, "EQUIVALENT (pinned by a): r")]` | `["EQUIVALENT kill pins 1 ids, need 2"]` |
     | `3-pin` | `[("EQUIV", 4, "EQUIVALENT (pinned by a, b, c): r")]` | `["EQUIVALENT kill pins 3 ids, need 2"]` |
     | `no-pin` | `[("EQUIV", 4, "EQUIVALENT: x")]` | `["EQUIVALENT kill without (pinned by ...)"]` |
     | `0-equivalent` (C2) | `[("EQUIV", 4, "test_pipeline_check.py::x")]` | `["0 EQUIVALENT kills, need exactly 1"]` |
     | `2-equivalent` | `[("OTHER", 4, "EQUIVALENT (pinned by a, b): r")]` | `["2 EQUIVALENT kills, need exactly 1"]` |
     | `other-site` | `[("EQUIV", 4, "test_pipeline_check.py::x"), ("OTHER", 4, "EQ")]` | `["EQUIVALENT kill at {other} column 4, need {equiv} column 4"]` |
     | `other-column` (C3) | `[("EQUIV", 4, "test_pipeline_check.py::x"), ("EQUIV", 3, "EQ")]` | `["EQUIVALENT kill at {equiv} column 3, need {equiv} column 4"]` |
   - (c) `test_log_plan_only_round_zero_counts(tmp_path)`, exactly 03 step 7:
     - `_request` and `_steps` 01-06, with 06 `Verdict: FAIL (round 1)`;
     - the round-1 `_log_line`s I1 `FIT | 1 files planned`, I2 `1 files changed | tests 1 passed in 0.01s`, I3 `FAIL | sent to audit: no`;
     - then `assert _log(tmp_path, "I1", "999", "FIT | 0 files planned")[0] == 0` and `assert _log(tmp_path, "I2", "999", "0 files changed | tests 1 passed in 0.01s")[0] == 0`;
     - then `_written` for both.

     Docstring: "Item 118: a plan-only round's `0 files planned` and a no-code round's `0 files changed` are accepted by --log."
   - (c) `test_zero_count_rule_texts()`, exactly 03 step 6, reading `.claude/agents/i2-builder.md` and `.claude/agents/i1-reviewer.md`.
2. **.claude/agents/i2-builder.md** (RULE_PATHS; the person approves in the PR). In step 4 (L21), after "Paste the command with the number.", add 03 step 5's sentence word for word. It starts "`<n>` in the log line is the sum ..." and ends "... (`M `, `A `, `MM`, `AM`) (item 118)." Change nothing else, including the 112 log line.
3. **.claude/agents/i1-reviewer.md** (RULE_PATHS). After the L18 `Log fields:` sentence ("... in this format."), and before "Never type a log line by hand (item 045).", add: "A plan-only round (no file to create or edit) ends `Log fields: <verdict> | 0 files planned`, never an earlier round's count (item 118)." Write a plain `|`, not 03's table-escaped `\|`.

Files planned: 3. Each one is edited, and none is new.

## Tests and checks
`RULES BRANCH:` lists only remote branches not merged into HEAD (`git branch -r --no-merged HEAD`), so on this branch's own checkout it normally reads `none` and does not name this branch's or its base branch's rule change; if it does name this branch, the remote has commits this checkout lacks (fetch and compare). To see the rule files this branch and its unmerged base change, run `git diff --stat origin/main...HEAD -- .claude templates scripts/check_pipeline.py scripts/check_handoff.py`; never switch this checkout to origin/main (item 113).
A check that another branch adds X (a caller, a key, a rule) counts only the lines that branch added since its merge base with HEAD: after `git fetch origin`, run `python3 scripts/check_pipeline.py --added '<regex>' -- <path>...`, which diffs each `git merge-base --all HEAD <ref>` base against the ref and counts the matching `+` lines (k = 0 only when every base gives 0; with two or more bases a clean `git merge-tree` result decides); a `not computed` line means keep the old code; never compare a branch's text with HEAD's (item 117). (118 makes no claim about another branch, so `--added` is not needed.)

1. **Pre-check (03 step 0), in 05, after 114-117 and 115 land.** Paste:
   - `len(SITE_ROWS)` (want 17);
   - the count of kills starting `EQUIVALENT` (want 1);
   - `src.count(S7_SITE)` (want 1);
   - the Grep hits for the pins listed in Extra research;
   - a Grep of tests/ for `0 files changed` (want 0 hits before the build).

   If any differs, stop and send it back to I1.
2. **Unmutated runs.**
   - `python3 -B -m pytest -q -p no:cacheprovider -rs tests/test_pipeline_check.py tests/test_real_data_field.py`: all pass, and `-rs` shows no skip for the 4 `test_s7_from1_same_output` ids.
   - The full suite `python3 -m pytest -q`, before and after the build (summary lines, Suite line per i2).
   - `python3.11 -m py_compile tests/test_pipeline_check.py` where available (RI-008).
   - The census tests (`test_from_site_census*`, `test_from_names_only_in_compares*`) pass unmutated.
3. **Mutants.** Each runs in a scratch worktree (`git worktree add --detach` inside I2's mkdtemp dir, not shallow), with the 3 built files copied in. Each is under the item-107 guard (`PYTHONDONTWRITEBYTECODE=1`, a fresh `PYTHONPYCACHEPREFIX`, env-check line pasted). First assert that the replaced text occurs exactly once, then restore with `git checkout HEAD -- <file>` or from the copy.

   Code mutants run the two-file command above. M8, M8b and K7' run the full suite. Text mutants T1-T10 run only the pinning test id, because they change only a string that one test reads. 05 pastes the summary line and failing ids for each. A difference from the set below goes back to I1. Failures that name only items sent back are listed as item 071 and are not a difference.

   | ID | File: text → mutant | Must fail exactly |
   |---|---|---|
   | M1 (A6 restated) | tests: `elif len(pins) != 2:` → `elif False:` | `[1-pin]`, `[3-pin]` |
   | M2a | `elif len(pins) != 2:` → `elif len(pins) < 2:` | `[3-pin]` |
   | M2b | `elif len(pins) != 2:` → `elif len(pins) > 2:` | `[1-pin]` |
   | M3a | `if len(found) != 1:` → `if len(found) < 1:` | `[2-equivalent]` (falls through to found[0] = the OTHER row at column 4, so a site message instead of the count) |
   | M3b | `if len(found) != 1:` → `if len(found) > 1:` | `[0-equivalent]` (IndexError on found[0]) |
   | M4a | `if (site, col) != (EQUIV_SITE, 4):` → `if site != EQUIV_SITE:` | `[other-column]` |
   | M4b | same line → `if col != 4:` | `[other-site]` |
   | M5 | `if pins is None:` → `if False:` | `[no-pin]` (TypeError on len(None)) |
   | M9 | `if col >= 3 and k.startswith("EQUIVALENT")` → `if col >= 4 and k.startswith("EQUIVALENT")` | `[other-column]` (0 found instead of the column message) |
   | M10 | `if col >= 3 and k.startswith("EQUIVALENT")` → `if col >= 3` | `test_from_site_census` and all 7 `test_from_site_census_equivalent_problems` ids (34 found) = 8 ids |
   | K7' | scripts/check_pipeline.py: the one `>= TIMED_FROM \` (L1094) → `>= TIMED_FROM - 1 \` | exactly the 4 `test_s7_from1_same_output` ids, each at the guard line, with the S7_GUARD text in each failure |
   | M8 | scripts/check_pipeline.py L493: `I2_TIMED = rf"\d+ files? changed` → `I2_TIMED = rf"[1-9]\d* files? changed` | `test_log_plan_only_round_zero_counts`, `test_repo_pipeline_has_no_skipped_items` (100's `0 files changed` line → INCOMPLETE: 100) = 2 ids |
   | M8b | scripts/check_pipeline.py L573: `\| \d+ files planned` → `\| [1-9]\d* files planned` | traced: `test_log_plan_only_round_zero_counts` (format refusal); the I1 (D5) param of `test_log_after_blocked_or_not_a_fit_is_written` (NOT A FIT line no longer fullmatches, so `_sent_back` False and rule D refuses R1); `test_round_content_refusal[04-fit]` and `[04-unfilled]` (no open round, so the "no longer says" message is absent); `test_round_open_refuses_later_step` (I1 send-back not seen, so `--log I2` exit 0) = 5 ids. Repo logs have 0 I1 `0 files planned` lines, so `test_repo_pipeline_has_no_skipped_items` is not expected to fail. The last 3 are traced through `_sent_back` only: if one passes, I2 names the code line that keeps it green |
   | T1 | S7_GUARD: delete `not a kill` | `test_s7_guard_text_written` |
   | T2 | S7_GUARD: delete `(item 118)` | same |
   | T3 | docstring: delete `` `git not on PATH` `` → `` `git` `` | same |
   | T4 | docstring: delete `, shown only under `-rs`` | same |
   | T5 | docstring: delete both `(item 118)` | same |
   | T6 | S7_GUARD: append ` L1`; separately, the docstring: append ` x:1` (2 runs) | same, each run |
   | T7 | i2-builder.md: delete the whole (item 118) sentence (03 M7) | `test_zero_count_rule_texts` |
   | T8 | i2-builder.md: delete `` print `git exit 0` `` from the sentence | same |
   | T9 | i1-reviewer.md: delete `A plan-only round` | same |
   | T10 | i1-reviewer.md: `0 files planned` → `<n> files planned` | same |

   Not run (equivalent or covered):
   - Dropping `col >= 3 and`: equivalent, because no column 0-2 text in SITE_ROWS or any case starts with `EQUIVALENT` (cases edit only columns 3-4).
   - Removing `"(item 118)" in text` for i2 or i1 on its own: covered by T7. The phrase occurs only in the new sentence, so deleting the sentence deletes it.
   - The `_written` conjuncts in the step-7 test: equivalent for 118. They guard write_log's write after exit 0, which `test_log_after_i3_fail_is_written` already pins. 118 adds no write path.
4. **Measure (03 step 9).** 05 Costs: the collected-id delta (want +10) and the two-file and full-suite times before and after.

## Rule trace
| 03 rule (map step or correction section) | Plan line, or DROPPED: <reason> |
|---|---|
| Scope note: RULE_PATHS, person approves | Files 2, 3 (RULE_PATHS, PR approval). Its "`RULES BRANCH:` will name the branch" is corrected by C6 and Tests standing line (item 113) |
| Step 0 pre-read | Tests 1; I1 re-read on HEAD (Extra research) |
| Step 1 S7_GUARD constant + assert message | Files 1 (a), text fixed by C1 so it contains `(item 118)` |
| Step 1 docstring sentences | Files 1 (a), word for word |
| Step 1 SITE_ROWS comment line | Files 1 (a) |
| Step 2 `test_s7_guard_text_written` | Files 1 (a); 4 regex checks merged into one alternation loop (same two strings, same two patterns); mutants T1-T6 |
| Step 3 `_equivalent_problems` helper + census edit | Files 1 (b); census lines L6237-L6240 replaced |
| Step 4 negative test, 5 cases | Files 1 (b), 7 cases (C2 `0-equivalent`, C3 `other-column`); `case` param dropped (ids carry it); OTHER computed in body (C5) |
| Step 5 i2-builder sentence | Files 2 |
| Step 5 i1-reviewer sentence | Files 3 (plain `\|` → `|`) |
| Step 5 "112 log line stays" | Files 2 (no log edit; I1 does not touch logs/) |
| Step 6 `test_zero_count_rule_texts` | Files 1 (c); T7-T10 |
| Step 7 `test_log_plan_only_round_zero_counts` | Files 1 (c); M8, M8b |
| Step 8 mutants M1-M8, K7' | Tests 3: M1, M2a(=M2), M3a(=M3), M4a+M4b (replace M4), M5, K7', T3-T4 (=M6), T7 (=M7), M8; added M2b, M3b, M9, M10, M8b, T1, T2, T5, T6, T8-T10 |
| Step 9 measure, delta 8 | Tests 4, delta now 10 (1 + 7 + 1 + 1) |
| Missing inputs: git binary | Tests 2 (`-rs`, 0 skips for Layer 2); existing `NO_GIT` |
| Missing inputs: S7 site text 0 or 2+ | K7' (0 case measured); 2+ case: DROPPED as a test: building a second identical gate line is the same guard assert, reasoned in 03 Numbers |
| Missing inputs: EQUIVALENT 0 or 2+ | `[0-equivalent]`, `[2-equivalent]` |
| Missing inputs: pin absent or not 2 | `[no-pin]`, `[1-pin]`, `[3-pin]` |
| Missing inputs: OTHER row absent | C5: IndexError in the one test body (fails, never passes). No fixture: SITE_ROWS is the live table, 16 of 17 rows qualify |
| Missing inputs: git status output for a no-code round | Files 2 rule (`git exit 0` required, else stop); T8 pins it |
| Missing inputs: paths not from this round / index-side | Files 2 rule (name them in 05) |
| Missing inputs: delta/timings | Tests 4 |
| Missing inputs: screen tickers | DROPPED: n/a, no screen |
| Fact-check fixes (11) | Applied as 03 wrote them: no "still collected" claim (docstring), problem-list helper (no `pytest.raises`), no count in S7_GUARD, `git exit 0` rule, `MM`/`AM` named |
| Self-check rows 1-10 | Re-derived by I1 for HEAD; rows 2/5/8/9 extended by Tests 3 and 4 |

## Guardrail tests
- Feasibility: 1 EQUIVALENT kill of 34 at (EQUIV_SITE, 4) with 2 pins (I1 read L6167-L6172) → `test_from_site_census` (`_equivalent_problems(SITE_ROWS) == []`). S7 site `>= TIMED_FROM \` count 1 (scripts/check_pipeline.py L1094) → the S7_GUARD assert in `test_s7_from1_same_output` (K7'). One `0 files changed` I2 line in logs/ (item 100) → `test_repo_pipeline_has_no_skipped_items` under M8.
- Missing inputs:
  - no EQUIVALENT → `[0-equivalent]`;
  - no pin → `[no-pin]`;
  - wrong pin count → `[1-pin]`, `[3-pin]`;
  - no OTHER row → IndexError in `test_from_site_census_equivalent_problems` (C5);
  - no git → `NO_GIT` skip, which must show 0 skips in 05's `-rs` run;
  - git status failed → Files 2 rule, pinned by T8.
- Compound checks:
  - `_equivalent_problems` count, tests (new) `if len(found) != 1` → M3a (`[2-equivalent]`, assert), M3b (`[0-equivalent]`, crash).
  - Place, `(site, col) != (EQUIV_SITE, 4)` → M4a (`[other-column]`, assert), M4b (`[other-site]`, assert).
  - Pins, `pins is None` / `len(pins) != 2` → M5 (`[no-pin]`, crash), M1/M2a (`[3-pin]`, assert), M1/M2b (`[1-pin]`, assert).
  - Comprehension `col >= 3 and k.startswith(...)` → M9 (`[other-column]`, assert), M10 (census + 7 cases, assert); dropping `col >= 3 and` is equivalent: no column 0-2 text starts with EQUIVALENT.
  - `test_s7_guard_text_written` conjuncts → T1, T2, T3, T4, T5, T6 (assert).
  - `test_zero_count_rule_texts` conjuncts → T7, T8, T9, T10 (assert); the two `(item 118)` conjuncts are covered by T7 and T9/T10 deletions, because the phrase occurs only in the new sentences.
  - `test_log_plan_only_round_zero_counts` → M8 (I2 form), M8b (I1 form); `_written` conjuncts equivalent: no 118 write path (item 114).

## Expected result
- After the build, `tests/test_pipeline_check.py tests/test_real_data_field.py` all pass, with +10 collected ids: `test_s7_guard_text_written` 1, `test_from_site_census_equivalent_problems` 7, `test_zero_count_rule_texts` 1, `test_log_plan_only_round_zero_counts` 1. No new skip, and the 4 Layer 2 ids pass (shown with `-rs`). The full suite is +10 passed against the pre-build run in the same checkout. No existing assertion changes, and no test pins a total (03 F19).
- Each mutant fails exactly its set in Tests 3. A6 is killed by name (M1 → `[1-pin]`, `[3-pin]`). K7' shows S7_GUARD at the guard for exactly 4 ids.
- No-code I2 rounds log `0 files changed` (with a `git exit 0` porcelain paste), and plan-only I1 rounds end `0 files planned`. Both forms are accepted by `--log`, which the new test pins.
- The person sees the two agent-file sentences in the PR (RULE_PATHS).

Log fields: FIT WITH CHANGES | 3 files planned
