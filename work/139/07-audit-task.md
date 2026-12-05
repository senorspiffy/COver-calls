# 07 Audit task - 139
I3 PASS (round 1) at head e1a038f (build bbc0325; the full 05 and the I2 log line are in e1a038f), on daily-fixes/2026-11-30 (rules branch). Two files changed outside work/ and logs/: tests/test_md_comments.py (+348) and tests/md_comment_fixture_8c9d8b3_recurring_issues.md (+175, the exact bytes of `git show 8c9d8b3:logs/recurring-issues.md`, sha256 9fdf2eca...). No file under ccbot/, config/, data/, scripts/, templates/ or .claude changed. Things to look at:
1. **Request "Done".**
   - At head, `test_repo_markdown_comments_closed` (18 files, openers >= 11) and `test_ri_headings_visible` (17 visible) pass.
   - With the 8c9d8b3 copy put in place of logs/recurring-issues.md (I3's probe in a scratch worktree), the test fails with `logs/recurring-issues.md:6 ... never closed; hides L6-L175` and 17 hidden headings.
   - Re-run this on a scratch worktree of main once 139 is merged (RI-017 GUARDED condition: M1 KILLED on main).
2. **Dropped-closer limit (04 C7/C11).** Head's RI-017 entry holds three literal closer strings (L187, L188, L191, in backticks). So when L13 is dropped from today's file, the comment ends at old L187, and only the heading check catches it (I3 probe: `test_ri_headings_visible` fails, hidden 14, 31, ...). Decide the RI-017 wording: 05's note for A1 (C1 scope narrowed to agents/ and commands/, C11 limit).
3. **Extra tests (05 Deviation 2).** I3 judged them within 04's "each key row with a fixture it fails". These are 7 fixtures (fence edges, info-string backtick, BOM not at offset 0), 1 heading negative and `test_scan_paths_reports_every_file`. Check that each expected value follows CommonMark §4.5/§4.6 as 06 argues.
4. **Mutants.**
   - I3's runner at e1a038f2a4c7 (BASE 49 ids, ROWS 90) matches 05's 86 rows cell for cell, except that c24 is a timeout instead of no junit.
   - Every M1-M18 is KILLED. 7 rows are equivalent survivors (c05, c21, c27, c29, c32, c36, no1). 5 rows are ERROR (non-terminating: c23-c25 MemoryError under `ulimit -v 3000000`; c31 fails `[unclosed]` and loops elsewhere; c34 hangs on `short_gt`).
   - Decide whether ERROR is acceptable coverage for these keys (I3: yes, each one is caught by a fixture).
   - Mutant runs on this file must use the memory cap, or c23 exhausts memory.
5. **I3 rows.**
   - x1 and x2 (RI-002 defaults put back) are KILLED.
   - x3 (04 C10's example M18 form) is KILLED by 2 ids but not by the synthetic test (head L191's closer follows a quote).
   - x4 (a missing, not empty, scope dir not reported) SURVIVED. No tmp test deletes a dir, and on the real repo `test_scope_pins` would still fail. Decide whether this is worth a fixture.
6. **Label slip.** 05's table says M4 is the "same edit as c39". M4 is actually `[ \t]*` and c39 is `\s*`. Both are killed by four_space and tab. 06 labels it correctly.
7. **Follow-up (03 step 9, 05).** work/*/*.md and logs/audit/*.md are out of the test's scope. check_pipeline `_md_lines` drops comments before it tracks fences (the 077 gap, L357-360). Because of this, 05 and 06 avoid closer strings after any opener. Decide whether to open an item.
8. **Branch-level red suite (not this item).** `test_repo_pipeline_has_no_skipped_items` fails at head on the existing `I3 FAIL: 122`, `LOOP LIMIT: 122`, `RULE NOT SEEN: 083` and `UNTRACKED CHANGE: ab4effa` lines. Head suite: 1 failed, 1663 passed, 1 skipped (05's base 1614 + 49).
9. **python3.10** is not on PATH in this container. RI-008 coverage rests on python3.11 py_compile (exit 0).
10. **Near miss (RI-001 shape, not counted).** 03 step 5 and 04 round 1 asserted an outcome for the synthetic case that nobody had computed. I2 caught it before building.
A1 result: PASS (2026-12-01, logs/audit/2026-12-01-139.md)
