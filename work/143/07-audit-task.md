# 07 Audit task - 143
I3 PASS (round 2), at head ecfa308 on daily-fixes/2026-12-09. The round-2 build is 0fe1a9c. Round 1's build was 2f41b19 (head c9708f6).

Earlier round:
- Round 1 FAIL, sent to I1 and I2.
  - F-1: the C1 condition "or it prints `not checked` lines" matched the permanent `LOG TIME:`/`LOG BATCH:` 048/083 notes on every output, so the approved parent-commit clause could never apply.
  - F-2: 05 applied a narrower reading without listing it as a deviation.

Round 2 changes only the C1 parenthesis in T143_I2: .claude/agents/i2-builder.md L20 and the `T143_I2` constant in tests/test_pipeline_check.py. run-item.md (T143_RUN), both templates (T143_TPL) and the three tests are round 1's build, unchanged. Nothing under ccbot/, config/ or scripts/ changes.

Things to look at:
1. **Rule text for the person (RULE_PATHS).** These are the four edited rule files: i2-builder.md L20, run-item.md last line, templates/build-report.md L13 and templates/verification.md L11. The person approved request.md L15 ("Person OK", L20). C1 is I1's addition. I1 and I3 judge its round-2 form to be a narrowing only: it voids the clause only when the parent output is clone-blind or absent. Confirm that you agree, or ask the person.
2. **The narrowed condition's reach.** Check that the three texts (`shallow clone; run git fetch --unshallow`, `single-branch clone; run git remote set-branches`, `not checked (no git)`) are what scripts/check_pipeline.py prints (SHALLOW_TEXT L2794, SINGLE_TEXT L2797, L3065/L3072-L3080). I3 measured them live:
   - they void the clause in 3 of 3 clone states that cannot compare history (a depth-1 clone, a single-branch clone, and a `git archive` copy without .git);
   - they void it in 0 of 3 full-clone outputs (c031671, 0fe1a9c, ecfa308) and in 0 of 13 past 05/06 files (06 round 2 table).
   If check_pipeline ever rewords SHALLOW_TEXT or SINGLE_TEXT, this rule text goes stale silently. No test ties the rule to the constants. Decide whether that is a follow-up.
3. **RI-001 bookkeeping.** Decide whether round 1's F-1 (a condition written without a count) is an RI-001 occurrence or a near miss. It was caught at I3 before merge, and fixed with a counted figure in 04 round 2.
4. **Residual (information, 04 round 2).** A failing line that itself reads `not checked (...)` for a non-clone reason, for example `LOOP LIMIT: not checked (<file> unreadable; item 130)`, is now compared like any other line. If it is identical at the parent, "any" covers it. This joins follow-up (i) for the person, together with round 1's follow-ups (i) and (ii).
5. **Fail-safe text match (observation).** The condition is a fixed-string match that an agent applies, not code (item 059 is not triggered). A false hit can only void the clause, never excuse a line. Confirm that you agree with this reading under RI-012.
6. **Suite and repo test.** Both I2 and I3 got `1 failed, 1913 passed, 1 skipped`. The only failure is test_repo_pipeline_has_no_skipped_items, with these lines:
   - `I3 FAIL: 122, 143` and the item lines, which are (a), the 071 clause;
   - `LOOP LIMIT: 122 (...)`, which is (b): identical at the parent c031671 and at 4cbe362.
   After this 06/07, 143 should leave the I3 FAIL list and show `awaiting A1`.
7. **Mutant evidence.**
   - 05 round 2 (I2, at 0fe1a9c): a1-a6, all KILLED.
   - 06 round 2 (I3, at ecfa308): a1-a6 plus i3d/i3e, all KILLED.
   - 06 round 1 (at c9708f6): 10 rows, all KILLED.
   Every pin is text equality. If you re-run anything, keep each runner call to at most 4 rows.
8. **Commit hygiene.** Item 145 commits (272c056, c031671) landed between 143's S0 and its build. 05 Deviation 6 compares at the real parent, c031671. Check that no 143 commit carries 145 files, or 145 commits carry 143 files.
A1 result: PASS (2026-12-10, logs/audit/2026-12-10-143.md)
