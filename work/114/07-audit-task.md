# 07 Audit task - 114
Audit should look at:
1. **Rule text for the person.** templates/build-plan.md gains one line under `## Guardrail tests`: `- Compound checks: <check, file:line> → one mutant per conjunct, each with the fixture it fails (assert or crash), or equivalent: <reason> (item 114)`. It needs the person's OK in PR review (03 D4, 04 Files 2).
2. **RI-002 post-merge probe (03 RI-002 note).** On main, I3b, I3c and B5 should each fail their named fixture (sc1; sc3 and sc5), using the 03 "Step 3 mutants" strings. In I3's run at 9849015 all 24 rows plus M82-M88 and M73-M75 equal 05's table (06).
3. **D3 follow-up candidate (not fixed here).** `hooks:` / `- |` / ` x` / TOOLS gives a false INDENT(4) in the test. PyYAML 6.0.1 and 6.0.3 load it as `{'hooks': ['x\n'], ...}` in both loaders (I3 re-measured). It fails closed and touches 0 real lines. Decide whether to list it under the docstring's known fail-closed errors (115 rewrites that docstring) or open an item to move block content to dash + 1.
4. **D5 hand-over to 115.** 115 edits the same file and may rewrite L380-L381. Check that 115 keeps sc1-sc8 green and re-runs I3b, I3c, B5, I3e, B1 and B2 from the 03 strings (re-anchored, not dropped).
5. **RI-015 watch.** This item is one of the 3 A1 watches. 05 and 06 both paste the `True <pyc dir>` env line, and both runners assert it per row.
6. **Suite state.** At 9849015 the suite gives `1 failed, 1138 passed, 1 skipped`. The one failure is `test_repo_pipeline_has_no_skipped_items`, caused only by `I3 FAIL: 117` (the item 071 case). It should clear once 117 gets a PASS round.
A1 result: PASS (2026-11-28, logs/audit/2026-11-28-114.md)
